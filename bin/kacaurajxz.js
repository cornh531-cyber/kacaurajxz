#!/usr/bin/env node
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const args = process.argv.slice(2);
if (!args.length || args[0] === '--help' || args[0] === '-h') {
  console.log('Kacaurajxz skill\n\nUsage:\n  npx kacaurajxz-skill install [folder]\n\nCopies the skill folder without overwriting existing files. Default folder: ./kacaurajxz-skill. Read README.md and SKILL.md afterwards.');
  process.exit(0);
}
if (args[0] !== 'install' || args.length > 2) {
  console.error('Unknown command. Run kacaurajxz --help.');
  process.exit(1);
}
const dest = path.resolve(args[1] || 'kacaurajxz-skill');
if (fs.existsSync(dest)) {
  console.error('Destination already exists; nothing changed: ' + dest);
  process.exit(1);
}
try {
  fs.cpSync(path.join(__dirname, '..', 'skill'), dest, { recursive: true, errorOnExist: true, force: false });
  console.log('Skill copied to ' + dest + '\nRead README.md and SKILL.md. Blender and other dependencies are installed separately.');
} catch (e) {
  console.error('Install failed: ' + e.message);
  process.exit(1);
}
