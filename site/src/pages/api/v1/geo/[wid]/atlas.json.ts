// The atlas manifest of a world: views, palette, layer URLs and derived figures (src/lib/atlas.ts).
import { worlds } from "../../../../../lib/content";
import { atlasJson } from "../../../../../lib/atlas";
import { json } from "../../../../../lib/api";
export const getStaticPaths = () => worlds().map((w) => ({ params: { wid: w.id } }));
export const GET = ({ params }: { params: { wid: string } }) => json(atlasJson(params.wid));
