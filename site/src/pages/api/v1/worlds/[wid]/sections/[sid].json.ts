import { worlds, sections } from "../../../../../../lib/content";
import { sectionJson, json } from "../../../../../../lib/api";
export const getStaticPaths = () => worlds().flatMap((w) => sections(w.id).map((s) => ({ params: { wid: w.id, sid: s.id } })));
export const GET = ({ params }: { params: { wid: string; sid: string } }) => json(sectionJson(params.wid, params.sid));
