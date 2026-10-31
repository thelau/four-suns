import { glossaryJson, json } from "../../../lib/api";
export const GET = () => json(glossaryJson());
