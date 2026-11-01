// The cartographer's GeoJSON export (atlas/data/<folder>/<layer>.geojson), copied verbatim into the build.
// Only the layers that exist are emitted; a world without an export has none.
import { worlds, atlasLayers, atlasLayerText, type AtlasLayer } from "../../../../../lib/content";
export const getStaticPaths = () =>
  worlds().flatMap((w) => atlasLayers(w.id).map((layer) => ({ params: { wid: w.id, layer } })));
export const GET = ({ params }: { params: { wid: string; layer: AtlasLayer } }) =>
  new Response(atlasLayerText(params.wid, params.layer), { headers: { "Content-Type": "application/geo+json; charset=utf-8" } });
