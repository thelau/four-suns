import { figures, figure } from "../../../../lib/content";
import { figureJson, json } from "../../../../lib/api";
export const getStaticPaths = () => figures().map((f) => ({ params: { fid: f.id } }));
export const GET = ({ params }: { params: { fid: string } }) => json(figureJson(figure(params.fid)));
