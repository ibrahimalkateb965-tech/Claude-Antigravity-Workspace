'use strict';

const fs = require('node:fs');
const path = require('node:path');

const event = JSON.parse(fs.readFileSync(0, 'utf8'));
const value = event.tool_input?.file_path;
const localName = typeof value === 'string' ? path.basename(value).toLowerCase() : '';

if (localName === 'mcp_config.json' || localName === '.credentials.json' ||
    (localName.startsWith('.env') && localName !== '.env.example')) {
  process.stderr.write('This hook protects local credential files.\n');
  process.exitCode = 2;
}
