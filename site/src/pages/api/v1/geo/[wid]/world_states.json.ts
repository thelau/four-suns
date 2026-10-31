// verbatim copy of content/geo/<wid>/world_states.json
import { worlds, geoFile } from "../../../../../lib/content";
export const getStaticPaths = () => worlds().map((w) => ({ params: { wid: w.id } }));
export const GET = ({ params }: { params: { wid: string } }) =>
  new Response(geoFile(params.wid, "world_states"), { headers: { "Content-Type": "application/json; charset=utf-8" } });
