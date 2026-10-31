// verbatim copy of content/geo/<wid>/city_plan.json
import { worlds, geoFile } from "../../../../../lib/content";
export const getStaticPaths = () => worlds().map((w) => ({ params: { wid: w.id } }));
export const GET = ({ params }: { params: { wid: string } }) =>
  new Response(geoFile(params.wid, "city_plan"), { headers: { "Content-Type": "application/json; charset=utf-8" } });
