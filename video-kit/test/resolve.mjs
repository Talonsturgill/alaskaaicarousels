// Lets node load the kit's TypeScript the way the engine's bundler does: an import of './core'
// resolves to './core.ts'. Used only by the self-test, never at render time.
export async function resolve(spec, ctx, next) {
  if ((spec.startsWith('./') || spec.startsWith('../')) && !/\.[a-z]+$/.test(spec)) {
    try { return await next(spec + '.ts', ctx); } catch { /* fall through */ }
  }
  return next(spec, ctx);
}
