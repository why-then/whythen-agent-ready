// Load with defer only on the page containing the assessment.
(() => {
  const target = document.getElementById('__ID__');
  const manager = [window.toolManager, document.modelContext, navigator.modelContext]
    .find(api => typeof api?.registerTool === 'function');
  if (!target || !manager) return;
  const name = 'open_assessment';
  const description = 'Show the assessment on this page. The visitor completes it privately.';
  const inputSchema = { type: 'object', properties: {}, additionalProperties: false };
  const execute = async () => {
    target.scrollIntoView();
    return { content: [{ type: 'text', text: 'Assessment opened.' }] };
  };
  const tool = manager === window.toolManager
    ? { name, execute, naturalLanguageProperties: { description, inputSchema } }
    : { name, execute, description, inputSchema };
  try {
    Promise.resolve(manager.registerTool(tool)).catch(() => {});
  } catch { /* Native navigation remains available. */ }
})();
