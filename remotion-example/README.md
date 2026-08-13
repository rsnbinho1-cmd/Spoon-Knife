# Remotion Example

A minimal [Remotion](https://www.remotion.dev/) project: one composition,
`HelloWorld`, that animates a title in with a spring scale-up and fades it
out over 90 frames (3 seconds at 30fps).

## Structure

- `src/index.ts` — entry point, calls `registerRoot`.
- `src/Root.tsx` — registers the `HelloWorld` composition (id, duration,
  fps, dimensions, default props).
- `src/HelloWorld.tsx` — the composition itself. Deterministic, frame-driven
  animation via `useCurrentFrame()`, `interpolate()`, and `spring()`.

## Running it

This example isn't wired into any package manager install in this repo —
add the project to a Node environment with the dependencies listed in
`package.json`, then:

```bash
npm install
npm start          # opens Remotion Studio to preview/scrub the timeline
npm run build       # renders out/hello-world.mp4
```

## Extending

- Add more `<Composition>` entries in `Root.tsx` for additional videos.
- Swap `titleText` via `defaultProps` or pass different `inputProps` at
  render time.
- See the root `CLAUDE.md` for guidance Claude Code uses when working across
  this repo.
