import { spawnSync } from "node:child_process";
import { readdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { type ExtensionAPI, isToolCallEventType } from "@earendil-works/pi-coding-agent";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const rulesDir = join(root, "rules");
const gitGuardrails = join(root, "hooks", "git-guardrails.sh");
const BLOCKED = 2;

function ruleBodies(): string {
	return readdirSync(rulesDir)
		.filter((name) => name.endsWith(".md"))
		.sort()
		.map((name) => readFileSync(join(rulesDir, name), "utf8").replace(/^---\n[\s\S]*?\n---\n/, "").trim())
		.join("\n\n");
}

export default function zstack(pi: ExtensionAPI) {
	pi.on("before_agent_start", (event) => {
		event.systemPromptOptions.sections.zstack_rules = ruleBodies();
	});

	pi.on("tool_call", (event, ctx) => {
		if (!isToolCallEventType("bash", event)) return undefined;
		const hook = spawnSync("sh", [gitGuardrails], {
			cwd: ctx.cwd,
			input: JSON.stringify({ tool_name: "Bash", tool_input: { command: event.input.command } }),
			encoding: "utf8",
		});
		return hook.status === BLOCKED ? { block: true, reason: hook.stderr.trim() } : undefined;
	});
}
