# UnlimitedBD Open WebUI Bridge

Created and owned by Shoukhin.

Provide a bounded non-streaming Open WebUI chat completion client with explicit model selection and normalized response handling.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the request preparation example. To submit a reviewed prompt to an authorized non-tool-enabled model, set OPENWEBUI_ACCESS_TOKEN privately and use python tool.py example.json --origin APPROVED_ROOT_ORIGIN. Credentials are never written to files.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Model ID, user text and output-token bound; optional authorized Open WebUI origin and API token from environment.

Output: Validated chat request or returned assistant text and usage.

Limitations: No model or tool provisioning. Operator must choose a model without side-effectful tools; remote model behavior is not sandboxed. Explicit execute only, no persistent chat state, no automatic retries.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#OpenWebui #Llm #ChatCompletions #LocalAi #ApiClient #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
