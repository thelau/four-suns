import { worlds } from "../../../../lib/content";
import { worldJson, json } from "../../../../lib/api";
export const getStaticPaths = () => worlds().map((w) => ({ params: { wid: w.id } }));
export const GET = ({ params }: { params: { wid: string } }) => json(worldJson(params.wid));
