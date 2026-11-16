# Update and remove zstack

[zstack docs](README.md)

To install zstack, see [Install](../README.md#install).

## Update

1. Get the changes.

	```bash
	git -C ~/.cursor/plugins/local/zstack pull
	```

2. In Cursor, run **Developer: Reload Window**.
3. In Claude Code, update the marketplace and the plugin.

	```bash
	claude plugin marketplace update zyaoj
	claude plugin update zstack@zyaoj
	```

4. In Codex, install the plugin again.

	```bash
	codex plugin add zstack@zyaoj
	```

## Uninstall

> **Warning:** Remove zstack from Claude Code and Codex before you delete the folder. They use the folder as their marketplace.

1. Remove zstack from Claude Code.

	```bash
	claude plugin uninstall zstack@zyaoj
	claude plugin marketplace remove zyaoj
	```

2. Remove zstack from Codex.

	```bash
	codex plugin remove zstack@zyaoj
	codex plugin marketplace remove zyaoj
	```

3. Delete the folder. This also removes zstack from Cursor.

	> **Warning:** This deletes your clone. Push your changes before you delete the folder.

	```bash
	rm -rf ~/.cursor/plugins/local/zstack
	```

Next: [Add to zstack](contribute.md).
