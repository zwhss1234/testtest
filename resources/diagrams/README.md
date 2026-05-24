This folder contains the Mermaid source for the robustness diagram.

Files:
- `robustness.mmd` — Mermaid diagram source.
 - `robustness.svg` — static SVG rendering of the diagram (saved here).

To render a PNG from `robustness.mmd` you can use the Mermaid CLI. Example (requires Node.js):

1. Install mermaid CLI:

```bash
npm install -g @mermaid-js/mermaid-cli
```

2. Render to PNG:

```bash
mmdc -i resources/diagrams/robustness.mmd -o resources/diagrams/robustness.png -w 1200
```

On Windows PowerShell, run the same commands in an elevated shell if needed.
