// generate-flame-mace.js
// Node.js script to generate a flame-variant mace model from the base mace model.
// Usage: node generate-flame-mace.js

const fs = require('fs');
const path = require('path');

const modelPath = path.join(__dirname, 'mace.json');
const texPath = path.join(__dirname, 'mace_flame.png');
const outputPath = path.join(__dirname, 'mace_flame.json');

const model = JSON.parse(fs.readFileSync(modelPath, 'utf8'));
const texB64 = fs.readFileSync(texPath).toString('base64');

model.credit = 'Made with Blockbench - Flame variant';
model.textures['1'] = 'data:image/png;base64,' + texB64;
model.textures['particle'] = 'data:image/png;base64,' + texB64;

fs.writeFileSync(outputPath, JSON.stringify(model, null, 1));
console.log('Generated:', outputPath);
console.log('Elements:', model.elements.length);