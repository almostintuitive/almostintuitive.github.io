// Draws the career graph. Mermaid only loads once the graph is near the screen, and only
// the parts this kind of diagram needs. The graph itself is written in content/_index.md.
{
  const graph = document.querySelector('.graph pre');
  const draw = async () => {
    const { default: mermaid } = await import('https://cdn.jsdelivr.net/npm/mermaid@12.4.1/dist/mermaid.esm.min.mjs');
    await document.fonts.load('600 17px "Albert Sans"');
    mermaid.initialize({
      startOnLoad: false, theme: 'base', fontFamily: '"Albert Sans",sans-serif',
      state: { useMaxWidth: false, nodeSpacing: 34, rankSpacing: 44 },
      themeVariables: { fontSize: '17px', primaryColor: '#a9daf2', primaryTextColor: '#2a0a12', primaryBorderColor: '#a9daf2', lineColor: '#16255e', transitionColor: '#16255e', specialStateColor: '#16255e' },
      themeCSS: `
        .node rect, .node path { rx: 0; ry: 0; stroke: none !important; }
        .nodeLabel { font-weight: 600; }
        .transition { stroke-width: 1.6px; }
        .drops rect, .drops path { fill: #ffc9ae !important; }
        .unravel rect, .unravel path { fill: #3d7fd0 !important; }
        .aperiodic rect, .aperiodic path { fill: #f0502a !important; }
        .leader0 rect, .leader0 path { fill: #8e1530 !important; }
        .leader0 .nodeLabel { color: #fff !important; }`,
    });
    await mermaid.run({ nodes: [graph] });
  };
  if (graph) new IntersectionObserver((e, watch) => {
    if (e.some(x => x.isIntersecting)) { watch.disconnect(); draw().catch(() => { graph.style.visibility = 'visible'; }); }
  }, { rootMargin: '800px' }).observe(graph.parentNode);
}
