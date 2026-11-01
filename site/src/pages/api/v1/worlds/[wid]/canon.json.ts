import { worlds, canonCard } from "../../../../../lib/content";
import { canonJson, json } from "../../../../../lib/api";
export const getStaticPaths = () => worlds().filter((w) => canonCard(w.id)).map((w) => ({ params: { wid: w.id } }));
export const GET = ({ params }: { params: { wid: string } }) => json(canonJson(params.wid));
