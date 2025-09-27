const assert = require('assert');
const { greet } = require('../src/index');

assert.strictEqual(greet(), 'Hello from OpenAI-Sora-SV minimal Node example');
console.log('Node test passed');
