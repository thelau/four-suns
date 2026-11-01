import { figures, figure } from "../../../../../lib/content";
import { panelJson, json } from "../../../../../lib/api";
export const getStaticPaths = () =>
  figures().filter((f) => f.form === "photo-grid" && f.cells.length > 1).flatMap((f) => f.cells.map((c) => ({ params: { fid: f.id, n: String(c.n) } })));
export const GET = ({ params }: { params: { fid: string; n: string } }) => json(panelJson(figure(params.fid), Number(params.n)));
