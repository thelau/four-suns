// OpenAPI 3.1 description of the static API. JSON Schemas are draft 2020-12 (OpenAPI 3.1 dialect).
import { site } from "./content";
import { API_VERSION } from "./api";
import { SITE_URL, API } from "./urls";

const str = { type: "string" } as const;
const strN = { type: ["string", "null"] } as const;
const int = { type: "integer" } as const;
const uri = { type: "string", format: "uri" } as const;
const uriN = { type: ["string", "null"], format: "uri" } as const;
const ref = (n: string) => ({ $ref: `#/components/schemas/${n}` });
const obj = (required: string[], properties: Record<string, unknown>, extra: Record<string, unknown> = {}) => ({
  type: "object", required, properties, ...extra,
});
const arr = (items: unknown) => ({ type: "array", items });

const schemas = {
  TurningPoint: obj(["year", "text"], { year: { type: ["integer", "null"] }, text: str }),
  Grade: obj(["grade", "note"], { grade: str, note: str, after_fixes: strN, date: strN, source: strN }),
  ImageSize: obj(["width", "height", "url"], { width: int, height: int, url: uri }),
  FigureSummary: obj(["id", "title", "form", "panels", "thumbnail", "url", "api"], {
    id: str, title: str, caption: str, form: { enum: ["photo", "photo-grid", "plate", "map"] }, panels: int,
    grade: strN, thumbnail: uri, url: uri, api: uri,
  }),
  Cell: obj(["n", "label", "box"], {
    n: { type: "integer", minimum: 1 }, label: str,
    box: obj(["x", "y", "w", "h"], { x: { type: "number", minimum: 0, maximum: 1 }, y: { type: "number", minimum: 0, maximum: 1 }, w: { type: "number", exclusiveMinimum: 0, maximum: 1 }, h: { type: "number", exclusiveMinimum: 0, maximum: 1 } }),
  }, { description: "One panel of a grid. box is the panel's rectangle as fractions of the image (uniform grid, reading order)." }),
  Figure: obj(["schema", "id", "world", "title", "caption", "kind", "form", "rows", "cols", "cells", "alt", "credits", "master", "images", "url", "links"], {
    schema: str, id: str, world: str, section: strN, group: strN, plate: int, title: str, caption: str, kind: str,
    form: { enum: ["photo", "photo-grid", "plate", "map"] }, rows: int, cols: int, cells: arr(ref("Cell")), labels_from: strN,
    alt: { type: "string", description: "Written for screen readers: what the image shows." },
    grade: { oneOf: [ref("Grade"), { type: "null" }] },
    credits: obj(["made_with"], { made_with: str, date: strN }),
    tags: arr(str),
    master: obj(["width", "height"], { width: int, height: int }),
    images: obj(["avif", "webp", "jpeg"], { avif: arr(ref("ImageSize")), webp: arr(ref("ImageSize")), jpeg: arr(ref("ImageSize")) }, { description: "Derivatives at 640, 1280, 1920 and 2880 px wide." }),
    url: uri,
    links: obj(["world", "section"], { world: uri, section: uriN }),
  }),
  Longform: obj(["id", "title", "lead", "markdown"], { id: str, title: str, lead: str, sources: arr(str), url: uri, markdown: { type: "string", description: "The canon text, Markdown." } }),
  Section: obj(["schema", "id", "world", "title", "chapter", "lead", "groups", "longform", "url", "links"], {
    schema: str, id: str, world: str, title: str,
    chapter: { oneOf: [obj(["id", "title"], { id: str, title: str }), { type: "null" }] },
    position: int, textual: { type: "boolean" },
    lead: obj(["markdown", "text"], { markdown: str, text: str }),
    special: { type: "object", description: "history: turning_point; dress: dress_code; grades: canon_notes, grades, review, missing, kit." },
    groups: arr(obj(["name", "figures"], { name: str, lead: str, row: { type: "boolean" }, figures: arr(ref("FigureSummary")) })),
    longform: arr(ref("Longform")),
    to_make: arr(str),
    url: uri,
    links: obj(["world", "prev", "next"], { world: uri, prev: uriN, next: uriN }),
  }),
  World: obj(["schema", "id", "name", "universe", "turning_point", "capital", "lead", "infobox", "chapters", "figures", "url", "links"], {
    schema: str, id: str, order: int, name: str, universe: str, turning_point: ref("TurningPoint"), capital: str, core: str,
    tension: { type: "string", description: "The central question of the world." }, accent: str, pattern: str, lead: str,
    infobox: arr({ type: "array", prefixItems: [str, str], minItems: 2, maxItems: 2 }),
    infobox_figures: { type: "object", additionalProperties: { oneOf: [ref("FigureSummary"), { type: "null" }] } },
    sections: arr(str), canon_notes: { type: "object", additionalProperties: str }, people_note: str,
    chapters: arr(obj(["id", "title", "sections"], {
      id: str, title: str, lead: str,
      sections: arr(obj(["id", "title", "url", "api"], { id: str, title: str, lead: str, figures: int, longform: arr(str), url: uri, api: uri })),
    })),
    longform: arr(obj(["id", "title"], { id: str, title: str, lead: str, section: strN, api: uriN })),
    figures: arr(str),
    url: uri,
    links: obj(["atlas", "world_states", "city_plan"], { atlas: uri, world_states: uri, city_plan: uri }),
  }),
  Index: obj(["schema", "version", "base_url", "counts", "worlds", "chapters", "endpoints"], {
    schema: str, version: str, content_schema: str, generated: str, base_url: uri, title: str, description: str, intro: str, access: str,
    counts: obj(["worlds", "sections", "figures", "glossary_terms"], { worlds: int, sections: int, figures: int, glossary_terms: int }),
    worlds: arr(obj(["id", "name", "universe", "url", "api"], { id: str, name: str, universe: str, turning_point: ref("TurningPoint"), capital: str, accent: str, sections: arr(str), url: uri, api: uri })),
    chapters: arr(obj(["id", "title", "sections"], { id: str, title: str, lead: str, sections: arr(str) })),
    endpoints: { type: "object", additionalProperties: str },
  }),
  Term: obj(["id", "term", "world", "definition", "see_also", "url"], { id: str, term: str, world: strN, definition: str, see_also: arr(str), url: uri }),
  Glossary: obj(["schema", "count", "terms"], { schema: str, count: int, terms: arr(ref("Term")) }),
  WorldStates: obj(["universe", "year", "states"], {
    universe: str, year: int, keeper: {}, conventions: { type: "object" },
    states: arr(obj(["id", "name", "kind"], { id: str, name: str, kind: str })),
    alliances: { type: "array" }, trade_routes: { type: "array" }, flashpoints: { type: "array" }, military: {}, world_population_m: { type: "number" },
  }, { description: "The canon world map of 2035 (copy of canon/<world>/world_states.json)." }),
  CityPlan: obj(["city", "districts"], {
    city: str, world: str, year: int, centre: {}, datum: {}, notes: {},
    districts: arr(obj(["id", "name"], { id: str, name: str })), water: {}, sacred_zone: {}, landmarks: {},
  }, { description: "The capital's plan on real coordinates, WGS84 (copy of canon/<world>/city_plan.json)." }),
};

const p = (name: string, description: string) => ({ name, in: "path", required: true, description, schema: { type: "string", pattern: "^[a-z0-9-]+$" } });
const ok = (schema: string, description: string) => ({
  description,
  content: { "application/json": { schema: ref(schema) } },
});
const get = (summary: string, schema: string, params: unknown[] = []) => ({
  get: { summary, operationId: summary.replace(/[^a-z]+/gi, "_").toLowerCase().replace(/^_|_$/g, ""), parameters: params, responses: { "200": ok(schema, summary), "404": { description: "Unknown id" } } },
});

export function openapi() {
  const S = site();
  return {
    openapi: "3.1.0",
    jsonSchemaDialect: "https://spec.openapis.org/oas/3.1/dialect/base",
    info: {
      title: `${S.title} ${S.subtitle} API`,
      version: API_VERSION,
      summary: "Static, read-only JSON for the Four Suns encyclopedia: worlds, sections, plates, glossary and map data.",
      description: `${S.intro}\n\nEvery file is generated at build time from content/ (schema ${S.schema}). Ids are stable slugs. Access terms for bots are not decided yet.`,
    },
    servers: [{ url: SITE_URL }],
    paths: {
      [`${API}/index.json`]: get("Index of worlds, chapters, sections and endpoints", "Index"),
      [`${API}/worlds/{world}.json`]: get("One world", "World", [p("world", "World id: mexica, inca, maya, haud")]),
      [`${API}/worlds/{world}/sections/{section}.json`]: get("One section of a world", "Section", [p("world", "World id"), p("section", "Section id, e.g. transport")]),
      [`${API}/figures/{figure}.json`]: get("One plate (figure)", "Figure", [p("figure", "Figure id, e.g. mexica-vehicles")]),
      [`${API}/glossary.json`]: get("All glossary terms", "Glossary"),
      [`${API}/geo/{world}/world_states.json`]: get("World map data of a world", "WorldStates", [p("world", "World id")]),
      [`${API}/geo/{world}/city_plan.json`]: get("Plan of a world's capital", "CityPlan", [p("world", "World id")]),
    },
    components: { schemas },
  };
}
