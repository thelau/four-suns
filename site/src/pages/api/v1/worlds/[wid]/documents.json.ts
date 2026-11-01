import { worlds, documents } from "../../../../../lib/content";
import { documentsJson, json } from "../../../../../lib/api";
export const getStaticPaths = () => worlds().filter((w) => documents(w.id).length).map((w) => ({ params: { wid: w.id } }));
export const GET = ({ params }: { params: { wid: string } }) => json(documentsJson(params.wid));
