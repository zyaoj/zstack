import { spawnSync } from "node:child_process";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { type ExtensionAPI, isToolCallEventType } from "@earendil-works/pi-coding-agent";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const rulesDir = join(root, "rules");
const gitGuardrails = join(root, "hooks", "git-guardrails.sh");
const ALLOWED = 0;
const BLOCKED = 2;
const BLOCK_MESSAGE = "zstack git-guardrails blocked this command.";
const HOOK_TIMEOUT_MS = 60_000;

function ruleBodies(): string {
	return readdirSync(rulesDir)
		.filter((name) => name.endsWith(".md"))
		.sort()
		.map((name) => readFileSync(join(rulesDir, name), "utf8").replace(/^---\n[\s\S]*?\n---\n/, "").trim())
		.join("\n\n");
}

function notChecked(cause: string) {
	return { block: true as const, reason: `zstack git-guardrails could not check this command, so it is blocked. ${cause}` };
}

function spawnFailure(error: NodeJS.ErrnoException, cwd: string): string {
	if (error.code === "ENOENT") return `sh could not start. Check that sh is on PATH and that ${cwd} exists.`;
	return `The hook did not finish. ${error.message}.`;
}

export default function zstack(pi: ExtensionAPI) {
	pi.on("before_agent_start", (event) => {
		event.systemPromptOptions.sections.zstack_rules = ruleBodies();
	});

	pi.on("tool_call", (event, ctx) => {
		if (!isToolCallEventType("bash", event)) return undefined;
		if (!existsSync(gitGuardrails)) return notChecked(`${gitGuardrails} does not exist.`);
		const hook = spawnSync("sh", [gitGuardrails], {
			cwd: ctx.cwd,
			input: JSON.stringify({ tool_name: "Bash", tool_input: { command: event.input.command } }),
			encoding: "utf8",
			timeout: HOOK_TIMEOUT_MS,
		});
		if (hook.error) return notChecked(spawnFailure(hook.error, ctx.cwd));
		if (hook.status === ALLOWED) return undefined;
		if (hook.status === BLOCKED && hook.stderr.startsWith(BLOCK_MESSAGE)) return { block: true as const, reason: hook.stderr.trim() };
		return notChecked(`The hook ended with ${hook.signal ?? `exit code ${hook.status}`}. ${hook.stderr.trim()}`);
	});
}
