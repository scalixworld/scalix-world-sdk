import { defineConfig } from '@hey-api/openapi-ts';

// Generates a fetch-based TypeScript client FROM the SDK lane spec at ../sdk-surface.json
// (the curated 114-op embed surface emitted by scripts/surface-segregation.py — NOT the
// full gateway spec, which legitimately also contains console-tier /api/v1 and /v1 ops).
// Output lands in src/generated/ and IS the package's public API since the cutover:
// src/index.ts re-exports it. Regenerate with: npm run generate:ts
// (regenerate the lane first when the API changes: python3 scripts/surface-segregation.py)
export default defineConfig({
  input: '../sdk-surface.json',
  output: {
    path: 'src/generated',
    postProcess: [],
    // Emit explicit .js extensions on relative imports so the tsc ESM output
    // is loadable by plain Node (extensionless specifiers only work in bundlers).
    importFileExtension: '.js',
  },
  // Fetch-based client — no extra runtime dependency beyond the global fetch.
  plugins: ['@hey-api/client-fetch'],
});
