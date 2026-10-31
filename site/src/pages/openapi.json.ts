import { openapi } from "../lib/openapi";
import { json } from "../lib/api";
export const GET = () => json(openapi());
