// Map palettes, light and dark (each chosen for its own surface, not flipped). Light follows the static maps' house
// style (maps/src/worldkit.py): ocean, coast, white borders, relation colours, China vermilion on every map.
export type Theme = "light" | "dark";
export interface Pal {
  ocean: string; cityLand: string; grat: string; coast: string; border: string; land: string; stateless: string;
  ink: string; ink2: string; muted: string; halo: string; haloSoft: string;
  rel: Record<string, string>; china: string; routeOther: string; flash: string;
  cityFill: string; cityStroke: string; water: string; waterLine: string; sacred: string;
  station: string; stationStroke: string; shade: string; light: string; atlas: Record<string, string>;
  bloc: string[]; extrusionTint: number; sky: string; horizon: string;
}

/** relation keys in legend order */
export const RELATIONS = ["self", "ally", "partner", "neutral", "rival", "hostile"] as const;
export const REL_LABEL: Record<string, string> = {
  self: "The Indigenous state", ally: "Ally (treaty cord)", partner: "Partner", neutral: "Neutral", rival: "Rival", hostile: "Hostile",
};

const light: Pal = {
  ocean: "#d7e3ea", cityLand: "#ece6da", grat: "#c3d3dd", coast: "#7f98a8", border: "#ffffff", land: "#e9e4d8", stateless: "#eef0ef",
  ink: "#2e2c28", ink2: "#5d5a53", muted: "#8b877e", halo: "#f7f4ee", haloSoft: "rgba(247,244,238,0.85)",
  rel: { ally: "#3f7d4e", partner: "#8fbf86", neutral: "#e9e4d8", rival: "#e0904f", hostile: "#b8322a" },
  china: "#c8452c", routeOther: "#5f7684", flash: "#b8322a",
  cityFill: "#fbf8f2", cityStroke: "#3a3833", water: "#a9c9da", waterLine: "#6f93a8", sacred: "#d9b13f",
  station: "#fbf8f2", stationStroke: "#2e2c28", shade: "rgba(74,52,30,0.55)", light: "rgba(255,252,245,0.35)",
  atlas: {},
  bloc: ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"],
  extrusionTint: 1, sky: "#ebe4d8", horizon: "#d7e3ea",
};

const dark: Pal = {
  ocean: "#1a2227", cityLand: "#2f2a24", grat: "#25313a", coast: "#56707f", border: "#15120f", land: "#3a342d", stateless: "#2f2d2b",
  ink: "#eee6da", ink2: "#cfc4b5", muted: "#a99d8e", halo: "#15120f", haloSoft: "rgba(21,18,15,0.85)",
  rel: { ally: "#5aa36e", partner: "#3f6a48", neutral: "#3a342d", rival: "#b9743f", hostile: "#d0493c" },
  china: "#d4553a", routeOther: "#8fa8b6", flash: "#e0584a",
  cityFill: "#201c18", cityStroke: "#eee6da", water: "#2b4a5c", waterLine: "#4f7488", sacred: "#e2bd4f",
  station: "#201c18", stationStroke: "#eee6da", shade: "rgba(0,0,0,0.6)", light: "rgba(255,240,220,0.10)",
  // the static maps' pastel political palette, stepped for the dark surface
  atlas: {
    "#efe0c4": "#4a4235", "#d9e5c9": "#3d4836", "#efd7ce": "#4d3c36", "#dcd9ea": "#3e3c4c", "#cfe5df": "#354842",
    "#ece6bd": "#48452f", "#e3d6e6": "#463c48", "#eef0ef": "#323433", "#e9e4d8": "#3a342d",
  },
  bloc: ["#3987e5", "#d95926", "#199e70", "#c98500", "#d55181", "#008300", "#9085e9", "#e66767"],
  extrusionTint: 0.82, sky: "#110f0d", horizon: "#1a2227",
};

export const palette = (t: Theme): Pal => (t === "dark" ? dark : light);
export const currentTheme = (): Theme =>
  document.documentElement.getAttribute("data-theme-resolved") === "dark" ? "dark" : "light";
