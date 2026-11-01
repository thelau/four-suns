import { worlds, openQuestions } from "../../../../../lib/content";
import { openQuestionsJson, json } from "../../../../../lib/api";
export const getStaticPaths = () => worlds().filter((w) => openQuestions(w.id)).map((w) => ({ params: { wid: w.id } }));
export const GET = ({ params }: { params: { wid: string } }) => json(openQuestionsJson(params.wid));
