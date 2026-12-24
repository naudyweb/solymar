//! Auditoría SEO del sitio estático. Correr desde la raíz del repo:
//! cargo run --manifest-path tools/seo-check/Cargo.toml [-- --dump precios.txt]
use regex::Regex;
use serde_json::Value;
use std::collections::{BTreeMap, BTreeSet};
use std::{fs, path::Path, process};

const DOMAIN: &str = "solymarparacas.com";

#[derive(Default)]
struct Page {
    title: String,
    description: String,
    h1: usize,
    canonical: Option<String>,
    hreflang: Vec<String>,
    twitter: Option<String>,
    types: Vec<String>,
    bad_json: Vec<String>,
    links: Vec<String>,
    prices: BTreeSet<String>,
    hours: BTreeSet<String>,
}

fn re(p: &str) -> Regex {
    Regex::new(p).unwrap()
}

fn decode(s: &str) -> String {
    re(r"&(#x?[0-9a-fA-F]+|[a-z]+);")
        .replace_all(s, |c: &regex::Captures| {
            let e = &c[1];
            let ch = match e {
                "amp" => Some('&'),
                "lt" => Some('<'),
                "gt" => Some('>'),
                "quot" => Some('"'),
                "apos" => Some('\''),
                "nbsp" => Some(' '),
                _ if e.starts_with("#x") => u32::from_str_radix(&e[2..], 16).ok().and_then(char::from_u32),
                _ if e.starts_with('#') => e[1..].parse().ok().and_then(char::from_u32),
                _ => None,
            };
            ch.map_or_else(|| c[0].to_string(), String::from)
        })
        .into_owned()
}

fn types_of(v: &Value, out: &mut Vec<String>) {
    match v {
        Value::Array(a) => a.iter().for_each(|x| types_of(x, out)),
        Value::Object(o) => {
            match o.get("@type") {
                Some(Value::String(s)) => out.push(s.clone()),
                Some(Value::Array(a)) => out.extend(a.iter().filter_map(|x| x.as_str().map(String::from))),
                _ => {}
            }
            if let Some(g) = o.get("@graph") {
                types_of(g, out);
            }
        }
        _ => {}
    }
}

fn parse(html: &str) -> Page {
    let mut p = Page::default();
    let html = re(r"(?s)<!--.*?-->").replace_all(html, "");

    let text = decode(&html).replace('\u{a0}', " ");
    for c in re(r"(US\$|S/\.?|USD|\$) ?(\d+(?:[.,]\d+)*)").captures_iter(&text) {
        p.prices.insert(format!("{} {}", &c[1], &c[2]));
    }
    for c in re(r"(?i)\b(\d{1,2}(?::\d\d)?) ?([ap])\.? ?m\b").captures_iter(&text) {
        p.hours.insert(format!("{} {}M", &c[1], c[2].to_uppercase()));
    }

    for c in re(r#"(?is)<script[^>]*application/ld\+json[^>]*>(.*?)</script>"#).captures_iter(&html) {
        match serde_json::from_str::<Value>(&c[1]) {
            Ok(v) => types_of(&v, &mut p.types),
            Err(e) => p.bad_json.push(e.to_string()),
        }
    }

    let body = re(r"(?is)<script\b.*?</script>|<style\b.*?</style>").replace_all(&html, "");
    if let Some(c) = re(r"(?is)<title[^>]*>(.*?)</title>").captures(&body) {
        p.title = decode(c[1].trim());
    }
    let tag = re(r#"<([a-zA-Z][\w-]*)((?:\s+[^\s"'=<>/]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'>]+))?)*)\s*/?>"#);
    let attr = re(r#"([^\s"'=<>/]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+)))?"#);
    for t in tag.captures_iter(&body) {
        let a: BTreeMap<String, String> = attr
            .captures_iter(&t[2])
            .map(|c| {
                let v = c.get(2).or(c.get(3)).or(c.get(4)).map_or("", |m| m.as_str());
                (c[1].to_lowercase(), decode(v))
            })
            .collect();
        let get = |k: &str| a.get(k).cloned();
        match t[1].to_lowercase().as_str() {
            "h1" => p.h1 += 1,
            "a" => p.links.extend(get("href")),
            "meta" => match get("name").as_deref() {
                Some("description") => p.description = get("content").unwrap_or_default(),
                Some("twitter:card") => p.twitter = get("content"),
                _ => {}
            },
            "link" => match get("rel").as_deref() {
                Some("canonical") => p.canonical = get("href"),
                Some("alternate") => p.hreflang.extend(get("hreflang")),
                _ => {}
            },
            _ => {}
        }
    }
    p
}

/// None: enlace externo o no navegable. Some(Ok): archivo destino. Some(Err): roto.
fn resolve(page: &str, href: &str, exists: &dyn Fn(&str) -> bool) -> Option<Result<String, String>> {
    let mut h = href.trim();
    let own = ["https://", "http://", "//"].iter().find_map(|s| h.strip_prefix(s));
    if let Some(rest) = own {
        let (host, path) = rest.split_at(rest.find(['/', '?', '#']).unwrap_or(rest.len()));
        if host.trim_start_matches("www.") != DOMAIN {
            return None;
        }
        h = if path.starts_with('/') { path } else { "/" };
    } else if h.split(['/', '?', '#']).next().unwrap_or("").contains(':') {
        return None; // mailto:, tel:, javascript:
    }
    let h = h.split(['?', '#']).next().unwrap_or("");
    if h.is_empty() {
        return Some(Ok(page.to_string()));
    }
    let mut parts: Vec<&str> = Vec::new();
    if !h.starts_with('/') {
        parts = page.split('/').collect();
        parts.pop();
    }
    let segs: Vec<&str> = h.split('/').collect();
    for s in &segs {
        match *s {
            "" | "." => {}
            ".." => {
                parts.pop();
            }
            s => parts.push(s),
        }
    }
    let path = parts.join("/");
    let is_dir = matches!(segs.last(), Some(&"" | &"." | &"..")) || path.is_empty();
    let index = if path.is_empty() { "index.html".into() } else { format!("{path}/index.html") };
    let candidates = if is_dir { vec![index] } else { vec![path.clone(), format!("{path}.html"), index] };
    Some(candidates.into_iter().find(|c| exists(c)).ok_or_else(|| href.to_string()))
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let dump = match args.as_slice() {
        [] => None,
        [flag, file] if flag == "--dump" => Some(file.clone()),
        _ => {
            eprintln!("uso: seo-check [--dump ARCHIVO]");
            process::exit(2);
        }
    };

    let mut pages = BTreeMap::new();
    for dir in ["", "en", "blog", "en/blog"] {
        let entries = fs::read_dir(if dir.is_empty() { "." } else { dir })
            .unwrap_or_else(|e| panic!("no se puede leer '{dir}' (¿corres desde la raíz?): {e}"));
        for e in entries {
            let name = e.unwrap().file_name().to_string_lossy().into_owned();
            if name.ends_with(".html") {
                let path = if dir.is_empty() { name } else { format!("{dir}/{name}") };
                let html = fs::read_to_string(&path).unwrap_or_else(|e| panic!("{path}: {e}"));
                pages.insert(path, parse(&html));
            }
        }
    }

    let exists = |p: &str| Path::new(p).is_file();
    let mut inbound: BTreeMap<String, BTreeSet<&str>> = BTreeMap::new();
    let mut broken: BTreeMap<&str, BTreeSet<String>> = BTreeMap::new();
    for (name, p) in &pages {
        for href in &p.links {
            match resolve(name, href, &exists) {
                Some(Ok(target)) if target != *name => {
                    inbound.entry(target).or_default().insert(name);
                }
                Some(Err(h)) => {
                    broken.entry(name).or_default().insert(h);
                }
                _ => {}
            }
        }
    }

    let (mut n_broken, mut n_bad) = (0, 0);
    for (name, p) in &pages {
        println!("== {name}");
        println!("  title ({}): {}", p.title.chars().count(), p.title);
        println!("  description ({}): {}", p.description.chars().count(), p.description);
        println!("  h1: {}", p.h1);
        println!("  canonical: {}", p.canonical.as_deref().unwrap_or("FALTA"));
        println!("  hreflang: {}", if p.hreflang.is_empty() { "FALTA".into() } else { p.hreflang.join(",") });
        println!("  twitter:card: {}", p.twitter.as_deref().unwrap_or("FALTA"));
        println!("  json-ld: {}", p.types.join(","));
        println!("  enlaces entrantes: {}", inbound.get(name).map_or(0, |s| s.len()));
        for e in &p.bad_json {
            println!("  JSON-LD INVALIDO: {e}");
            n_bad += 1;
        }
        for h in broken.get(name.as_str()).into_iter().flatten() {
            println!("  ENLACE ROTO: {h}");
            n_broken += 1;
        }
        println!("  precios: {}", join(&p.prices));
        println!("  horas: {}", join(&p.hours));
    }
    println!("\nTOTAL: {} páginas, {n_broken} enlaces rotos, {n_bad} bloques JSON-LD inválidos", pages.len());

    if let Some(file) = dump {
        let out: String = pages
            .iter()
            .map(|(n, p)| format!("{n}\tprecios\t{}\n{n}\thoras\t{}\n", join(&p.prices), join(&p.hours)))
            .collect();
        fs::write(&file, out).unwrap_or_else(|e| panic!("{file}: {e}"));
    }
    if n_broken + n_bad > 0 {
        process::exit(1);
    }
}

fn join(s: &BTreeSet<String>) -> String {
    s.iter().map(String::as_str).collect::<Vec<_>>().join(" | ")
}

#[cfg(test)]
mod tests {
    use super::resolve;

    #[test]
    fn resuelve_enlaces() {
        let files = ["index.html", "tours.html", "en/index.html", "en/tours.html", "blog/index.html", "blog/a.html"];
        let ex = |p: &str| files.contains(&p);
        let ok = |from, href| resolve(from, href, &ex).unwrap().unwrap();
        assert_eq!(ok("index.html", "tours"), "tours.html");
        assert_eq!(ok("index.html", "./#faq"), "index.html");
        assert_eq!(ok("index.html", "#faq"), "index.html");
        assert_eq!(ok("blog/a.html", "../"), "index.html");
        assert_eq!(ok("blog/a.html", "./"), "blog/index.html");
        assert_eq!(ok("blog/a.html", ".."), "index.html");
        assert_eq!(ok("en/index.html", "../tours?x=1"), "tours.html");
        assert_eq!(ok("en/index.html", "tours"), "en/tours.html");
        assert_eq!(ok("index.html", "blog"), "blog/index.html");
        assert_eq!(ok("en/index.html", "/blog/a"), "blog/a.html");
        assert_eq!(ok("en/index.html", "https://solymarparacas.com/en/"), "en/index.html");
        assert!(resolve("index.html", "nada", &ex).unwrap().is_err());
        assert!(resolve("index.html", "https://api.whatsapp.com/send?phone=1", &ex).is_none());
        assert!(resolve("index.html", "https://reservas.solymarparacas.com/", &ex).is_none());
        assert!(resolve("index.html", "mailto:a@b.com", &ex).is_none());
    }
}
