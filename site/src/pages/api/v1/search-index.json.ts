import { searchIndexJson, json } from "../../../lib/api";
export const GET = () => json(searchIndexJson());
