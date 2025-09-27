// Minimal Node example for OpenAI-Sora-SV
function greet() {
  return 'Hello from OpenAI-Sora-SV minimal Node example';
}

if (require.main === module) {
  console.log(greet());
}

module.exports = { greet };
