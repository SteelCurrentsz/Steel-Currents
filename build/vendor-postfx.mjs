import * as esbuild from 'esbuild';
await esbuild.build({
  entryPoints: [process.argv[2]], bundle: true, format: 'esm', outfile: process.argv[3],
  absWorkingDir: process.cwd(), nodePaths: [process.cwd() + '/node_modules'],
  plugins: [{ name: 'three-ext', setup(b) { b.onResolve({ filter: /^three$/ }, () => ({ path: './three.module.js', external: true })); } }],
  banner: { js: '// three.js r185 post-processing passes (MIT), bundled against ./three.module.js\n// for Ultra Graphics. Rebuild: see render/ultrafx.js.' },
});
