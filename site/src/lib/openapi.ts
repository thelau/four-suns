// OpenAPI 3.1 description of the static API. JSON Schemas are draft 2020-12 (OpenAPI 3.1 dialect).
import { site, ATLAS_LAYERS } from "./content";
import { API_VERSION } from "./api";
import { SITE_URL, API } from "./urls";

const str = { type: "string" } as const;
const strN = { type: ["string", "null"] } as const;
const int = { type: "integer" } as const;
// URLs are root-relative until SITE_URL is set at build time, absolute after: both are URI references
const uri = { type: "string", format: "uri-reference" } as const;
const uriN = { type: ["string", "null"], format: "uri-reference" } as const;
const ref = (n: string) => ({ $ref: `#/components/schemas/${n}` });
const obj = (required: string[], properties: Record<string, unknown>, extra: Record<string, unknown> = {}) => ({
  type: "object", required, properties, ...extra,
});
const arr = (items: unknown) => ({ type: "array", items });

const schemas = {
  Licence: obj(["name", "url", "credit", "terms", "commercial"], { name: str, url: uri, credit: str, terms: uri, commercial: str, ai: str },
    { description: "May I use this? The terms every file carries: credit line, licence, what needs permission." }),
  TurningPoint: obj(["year", "text"], { year: { type: ["integer", "null"] }, text: str }),
  ImageSize: obj(["width", "height", "url"], { width: int, height: int, url: uri }),
  FigureSummary: obj(["id", "title", "form", "panels", "thumbnail", "url", "api"], {
    id: str, title: str, caption: str, form: { enum: ["photo", "photo-grid", "plate", "map"] }, panels: int,
    queued: { type: "boolean", description: "True when the image, or some of its panels, waits in the regeneration queue." }, thumbnail: uri, url: uri, api: uri,
  }),
  Cell: obj(["n", "label", "box"], {
    n: { type: "integer", minimum: 1 }, label: str,
    text: { type: ["string", "null"], description: "Reader caption: what the panel shows in the world and why it matters (1-2 sentences)." },
    pending_rerender: { type: "boolean", description: "True when a queued re-render will replace this panel; the text describes the current picture." },
    box: obj(["x", "y", "w", "h"], { x: { type: "number", minimum: 0, maximum: 1 }, y: { type: "number", minimum: 0, maximum: 1 }, w: { type: "number", exclusiveMinimum: 0, maximum: 1 }, h: { type: "number", exclusiveMinimum: 0, maximum: 1 } }),
  }, { description: "One panel of a grid. box is the panel's rectangle as fractions of the image (uniform grid, reading order)." }),
  Figure: obj(["schema", "id", "world", "title", "caption", "kind", "form", "rows", "cols", "cells", "alt", "credits", "master", "images", "url", "links"], {
    schema: str, id: str, world: str, section: strN, group: strN, plate: int, title: str, caption: str, kind: str,
    form: { enum: ["photo", "photo-grid", "plate", "map"] }, rows: int, cols: int, cells: arr(ref("Cell")),
    alt: { type: "string", description: "Written for screen readers: what the image shows." },
    queue: obj(["panels", "whole"], { panels: arr(int), whole: { type: "boolean" } }, { description: "Panels waiting in the regeneration queue; whole is true when the entire image will be remade." }),
    prompts: { ...arr(obj(["panel", "prompt"], { panel: { type: ["integer", "null"] }, prompt: str })), description: "The prompt that made the picture shown now: one per panel where panels were made apart (panel null: the whole picture). Empty for code-drawn plates and maps." },
    status: { type: "string", description: "\"final\", or what waits for regeneration, in words." },
    credits: obj(["made_with"], { made_with: str, date: strN }),
    tags: arr(str),
    panel_api: { type: ["string", "null"], description: "Template of the per-panel files ({n} = panel number); null when the image has no panels." },
    licence: ref("Licence"), cite: { type: "string", description: "A ready-to-paste citation." },
    master: obj(["width", "height"], { width: int, height: int }),
    images: obj(["avif", "webp"], { avif: arr(ref("ImageSize")), webp: arr(ref("ImageSize")) }, { description: "Derivatives at 640, 1280, 1920 and 2880 px wide." }),
    url: uri,
    links: obj(["world", "section"], { world: uri, section: uriN }),
  }),
  Panel: obj(["schema", "figure", "world", "panel", "of", "label", "box", "image", "url", "plate_api", "licence", "cite"], {
    schema: str, figure: str, world: str, section: strN, plate: int, plate_title: str, panel: { type: "integer", minimum: 1 }, of: int,
    label: str, text: { type: ["string", "null"] }, status: str,
    box: obj(["x", "y", "w", "h"], { x: { type: "number" }, y: { type: "number" }, w: { type: "number" }, h: { type: "number" } }),
    image: obj(["url", "width", "height"], { url: uri, width: int, height: int, note: str }),
    url: uri, plate_api: uri, licence: ref("Licence"), cite: str,
    prompt: { type: ["string", "null"], description: "The prompt that made this panel." },
  }, { description: "One panel of a grid plate, as its own page shows it." }),
  Longform: obj(["id", "title", "lead", "markdown"], { id: str, title: str, lead: str, sources: arr(str), url: uri, markdown: { type: "string", description: "The canon text, Markdown." } }),
  Section: obj(["schema", "id", "world", "title", "chapter", "lead", "groups", "longform", "url", "links"], {
    schema: str, id: str, world: str, title: str,
    chapter: { oneOf: [obj(["id", "title"], { id: str, title: str }), { type: "null" }] },
    position: int, textual: { type: "boolean" },
    lead: obj(["markdown", "text"], { markdown: str, text: str }),
    special: { type: "object", description: "history: turning_point; dress: dress_code; grades (What is real, what is invented): canon_notes, missing, regeneration_queue." },
    specs: arr(obj(["label", "value"], { label: str, value: str })),
    groups: arr(obj(["name", "figures"], { name: str, lead: str, row: { type: "boolean" }, figures: arr(ref("FigureSummary")) })),
    longform: arr(ref("Longform")),
    to_make: arr(str),
    url: uri,
    reality: { type: "string", description: "What in this topic is real and what is invented, as a rule of thumb." },
    licence: ref("Licence"), cite: { type: "string", description: "A ready-to-paste citation." },
    links: obj(["world", "prev", "next"], { world: uri, prev: uriN, next: uriN }),
  }),
  CanonCard: obj(["schema", "world", "constants", "in_words", "never"], {
    schema: str, world: str, universe: str, name: str, known_as: arr(str), how_to_use: str,
    constants: arr(obj(["name", "text"], { name: str, text: str })),
    in_words: obj(["wide", "close"], { wide: str, close: str }),
    scales: arr(obj(["name", "text"], { name: str, text: str, figure: strN, panel: { type: ["integer", "null"] }, plate: uriN })),
    looks: arr(obj(["name", "text"], { name: str, who: str, text: str, figure: strN, panel: { type: ["integer", "null"] }, plate: uriN })),
    reference_sheets: arr(obj(["id", "kind", "title", "image"], { id: str, kind: { type: "string", enum: ["ornament", "drawing"] }, title: str, text: str, width: { type: "integer" }, height: { type: "integer" }, image: uri, use: str })),
    mix: str, never: arr(str), respect: arr(str), url: uri, licence: ref("Licence"),
  }, { description: "What never changes in a civilisation, the words to describe it, its looks and its never-list." }),
  Documents: obj(["schema", "world", "documents"], { schema: str, world: str, note: str,
    documents: arr(obj(["id", "title", "markdown"], { id: str, title: str, kind: str, voice: str, date: str, place: str, summary: str, markdown: str, url: uri })) }),
  OpenQuestions: obj(["schema", "world", "markdown"], { schema: str, world: str, note: str, markdown: str }),
  MakingOf: obj(["schema", "pages"], { schema: str, pages: arr(obj(["id", "title", "markdown"], { id: str, title: str, lead: str, markdown: str, url: uri })) }),
  World: obj(["schema", "id", "name", "universe", "turning_point", "capital", "lead", "infobox", "chapters", "figures", "url", "links"], {
    schema: str, id: str, order: int, name: str, universe: str, turning_point: ref("TurningPoint"), capital: str, core: str,
    tension: { type: "string", description: "The central question of the world." }, licence: ref("Licence"), accent: str, pattern: str, lead: str,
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
    schema: str, version: str, content_schema: str, generated: str, base_url: { type: ["string", "null"], format: "uri", description: "The published origin, or null while URLs are root-relative." }, urls: str, title: str, description: str, intro: str, access: str,
    counts: obj(["worlds", "sections", "figures", "glossary_terms"], { worlds: int, sections: int, figures: int, glossary_terms: int }),
    worlds: arr(obj(["id", "name", "universe", "url", "api"], { id: str, name: str, universe: str, turning_point: ref("TurningPoint"), capital: str, accent: str, sections: arr(str), url: uri, api: uri })),
    chapters: arr(obj(["id", "title", "sections"], { id: str, title: str, lead: str, sections: arr(str) })),
    endpoints: { type: "object", additionalProperties: str },
  }),
  Term: obj(["id", "term", "world", "definition", "see_also", "url"], { id: str, term: str, world: strN, definition: str, see_also: arr(str), url: uri }),
  SearchIndex: obj(["schema", "count", "entries"], { schema: str, count: int, entries: arr(obj(["civilisation", "topic", "title", "lead", "url", "text"], { civilisation: str, topic: str, title: str, lead: str, url: str, text: str })) }),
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
  AtlasIndex: obj(["schema", "world", "name", "atlas", "counts", "capital", "top_partners", "view", "palette", "layers", "links"], {
    schema: str, world: str, name: str, universe: str, year: int, accent: str, turning_point: ref("TurningPoint"),
    atlas: { type: "boolean", description: "false while the world's GeoJSON export is not made: then layers is empty." },
    focus: { oneOf: [obj(["id", "name"], {
      id: str, name: str, population_m: { type: ["number", "null"], description: "People in the state as drawn (the core, where the canon counts a core and a whole)." },
      area_km2: { type: ["number", "null"], description: "Area of the drawn state polygon (the core where there is a split)." }, bbox: {}, capital: strN,
      core_label: { ...strN, description: "Name of the core count, e.g. 'federal core'; null when the state is counted one way only." },
      whole_label: { ...strN, description: "Name of the whole count, e.g. 'whole Federation'." },
      population_whole_m: { type: ["number", "null"] }, area_whole_km2: { type: ["number", "null"] }, area_core_km2: { type: ["number", "null"] },
    }), { type: "null" }] },
    capital: obj(["name"], { name: strN, population_m: { type: ["number", "null"] }, districts: int, area_km2: { type: ["number", "null"] }, transit_lines: int, stations: int, landmarks: int }),
    counts: obj(["states"], { states: int, world_population_m: { type: ["number", "null"] }, alliances: int, trade_routes: int, flashpoints: int, relations: { type: "object", additionalProperties: int } }),
    top_partners: arr(obj(["id", "name", "share_pct"], { id: str, name: str, share_pct: { type: "number" }, relation: strN })),
    alliances: arr(obj(["id", "name"], { id: str, name: str, kind: strN, members: int })),
    view: obj(["world"], { world: {}, city: {} }),
    palette: obj(["focus_fill", "china_fill"], { focus_fill: str, china_fill: str, use_colours: { type: "object", additionalProperties: str } }),
    labels: { type: "object", description: "Label points (pole of inaccessibility of the largest part) and areas: states {id: [lon, lat, km2]}, districts {id: [lon, lat]}." },
    relief: { type: "object", description: "Terrarium elevation tiles served by the site (resampled from the cartographer's local cache), or nulls." },
    glyphs: str,
    layers: { type: "object", additionalProperties: obj(["url"], { url: uri, bytes: { type: ["integer", "null"] } }) },
    links: { type: "object", additionalProperties: uriN },
  }, { description: "The atlas manifest of a world: views, palette, GeoJSON layer URLs and figures derived at build time." }),
  FeatureCollection: obj(["type", "features"], {
    type: { const: "FeatureCollection" },
    features: arr(obj(["type", "geometry", "properties"], {
      type: { const: "Feature" },
      geometry: { oneOf: [obj(["type", "coordinates"], { type: { enum: ["Point", "MultiPoint", "LineString", "MultiLineString", "Polygon", "MultiPolygon"] }, coordinates: { type: "array" } }), { type: "null" }] },
      properties: { type: "object" },
    })),
  }, { description: "GeoJSON (RFC 7946), WGS84 lon/lat. A null geometry marks a grouping drawn through its members (e.g. a world assembly)." }),
};

const p = (name: string, description: string) => ({ name, in: "path", required: true, description, schema: { type: "string", pattern: "^[a-z0-9-]+$" } });
const ok = (schema: string, description: string, type = "application/json") => ({
  description,
  content: { [type]: { schema: ref(schema) } },
});
const get = (summary: string, schema: string, params: unknown[] = [], type?: string) => ({
  get: { summary, operationId: summary.replace(/[^a-z]+/gi, "_").toLowerCase().replace(/^_|_$/g, ""), parameters: params, responses: { "200": ok(schema, summary, type), "404": { description: "Unknown id, or no export yet for this world" } } },
});
const layerParam = { name: "layer", in: "path", required: true, description: "GeoJSON layer of the atlas export", schema: { type: "string", enum: [...ATLAS_LAYERS] } };

export function openapi() {
  const S = site();
  return {
    openapi: "3.1.0",
    jsonSchemaDialect: "https://spec.openapis.org/oas/3.1/dialect/base",
    info: {
      title: `${S.title} API`,
      version: API_VERSION,
      summary: `Static, read-only JSON for ${S.title}, a civilisation design for four parallel worlds: worlds, sections, plates, glossary and map data.`,
      description: `${S.intro}\n\nEvery file is generated at build time from content/ (schema ${S.schema}). Ids are stable slugs. Every page of the site links its JSON twin (link rel=alternate, and the footer); every file carries its licence and a ready-to-paste citation. Terms: /use/.`,
    },
    servers: [{ url: SITE_URL || "/", description: SITE_URL ? "The published site" : "The host serving this file (URLs in the API are root-relative until the host is decided)" }],
    paths: {
      [`${API}/index.json`]: get("Index of worlds, chapters, sections and endpoints", "Index"),
      [`${API}/worlds/{world}.json`]: get("One world", "World", [p("world", "World id: mexica, inca, maya, haud")]),
      [`${API}/worlds/{world}/sections/{section}.json`]: get("One section of a world", "Section", [p("world", "World id"), p("section", "Section id, e.g. transport")]),
      [`${API}/worlds/{world}/canon.json`]: get("The canon card of a civilisation: call this first before making anything set in it", "CanonCard", [p("world", "World id")]),
      [`${API}/worlds/{world}/documents.json`]: get("Documents from inside a civilisation, 2035", "Documents", [p("world", "World id")]),
      [`${API}/worlds/{world}/open_questions.json`]: get("Questions only members of the culture can answer, with working answers", "OpenQuestions", [p("world", "World id")]),
      [`${API}/making-of.json`]: get("How Four Suns is made", "MakingOf"),
      [`${API}/figures/{figure}.json`]: get("One plate (figure)", "Figure", [p("figure", "Figure id, e.g. mexica-vehicles")]),
      [`${API}/figures/{figure}/{n}.json`]: get("One panel of a grid plate", "Panel", [p("figure", "Figure id"), p("n", "Panel number, 1-9")]),
      [`${API}/glossary.json`]: get("All glossary terms", "Glossary"),
      [`${API}/search-index.json`]: get("Every topic as one searchable record (for clients that search all civilisations at once)", "SearchIndex"),
      [`${API}/geo/{world}/world_states.json`]: get("World map data of a world", "WorldStates", [p("world", "World id")]),
      [`${API}/geo/{world}/city_plan.json`]: get("Plan of a world's capital", "CityPlan", [p("world", "World id")]),
      [`${API}/geo/{world}/atlas.json`]: get("Atlas manifest of a world", "AtlasIndex", [p("world", "World id")]),
      [`${API}/geo/{world}/{layer}.geojson`]: get("One GeoJSON layer of a world's atlas", "FeatureCollection", [p("world", "World id"), layerParam], "application/geo+json"),
    },
    components: { schemas },
  };
}
