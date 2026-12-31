#!/usr/bin/env node
/**
 * Dependency-free HTTP example. Route, method, auth and schema must come from
 * the current Orbistats contract for the product being integrated.
 */
const required = ["ORBISTATS_BASE_URL", "ORBISTATS_API_KEY", "ORBISTATS_AUTH_HEADER_NAME"];
const missing = required.filter((name) => !process.env[name]);

if (process.argv.includes("--help")) {
  console.log("Set ORBISTATS_BASE_URL, ORBISTATS_API_KEY and ORBISTATS_AUTH_HEADER_NAME.");
  console.log("Then replace VERIFIED_RELATIVE_PATH with a route from official documentation.");
  process.exit(0);
}
if (missing.length) {
  console.error(`Missing environment variables: ${missing.join(", ")}`);
  process.exit(2);
}

const base = process.env.ORBISTATS_BASE_URL.replace(/\/$/, "") + "/";
const route = "VERIFIED_RELATIVE_PATH"; // Not an actual endpoint.
const url = new URL(route, base);
const headers = { [process.env.ORBISTATS_AUTH_HEADER_NAME]: process.env.ORBISTATS_API_KEY };

try {
  const response = await fetch(url, { method: "GET", headers, signal: AbortSignal.timeout(15000) });
  if (!response.ok) throw new Error(`Upstream returned HTTP ${response.status}`);
  const payload = await response.json();
  if (payload === null || Array.isArray(payload) || typeof payload !== "object") {
    throw new Error("Expected a JSON object; validate against the endpoint contract.");
  }
  console.log(JSON.stringify(payload, null, 2));
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
