import { existsSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { delimiter, join } from "node:path";

const localPython = process.platform === "win32"
  ? join(".venv", "Scripts", "python.exe")
  : join(".venv", "bin", "python");
const python = existsSync(localPython) ? localPython : "python";
const result = spawnSync(python, process.argv.slice(2), {
  stdio: "inherit",
  env: { ...process.env, PATH: `${join(".venv", "Scripts")}${delimiter}${join(".venv", "bin")}${delimiter}${process.env.PATH ?? ""}` },
});
process.exit(result.status ?? 1);
