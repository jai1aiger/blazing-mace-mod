// generate-fire-blaze-mace.js
// Node.js script to generate fire mace with blazing hit effect
// Usage: node generate-fire-blaze-mace.js

const fs = require('fs');
const path = require('path');

const modelPath = path.join(__dirname, 'mace_flame.json');
const outputPath = path.join(__dirname, 'mace_fire_blaze.json');

// Read base fire mace model
const model = JSON.parse(fs.readFileSync(modelPath, 'utf8'));

// Add blazing hit texture as slot #2
model.textures['2'] = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAACgUlEQVR4nEXTy2tdVRQG8N85596bNGkeN42lKUqhIiiCqKEDQUH0H3DowGkGUghFzEQFHzOxCHaidODMkeBIBEEh1PoAMYG2xqKQpJFq9aZpmnfueWzZ5wQ8k71Za6/1rfV930lC+CkwixKDOIM1XMQl/38VDjCEZZzFppRX0MWvR0lHDWLxH0dFN7CAH7j8JZaO3q1LQmgHzuEa5/uMpJxqceFJLi7yekS6gydQNOjv3SXg7SI2GAzOVzzc4bU+RpnZ4nTGWMbfBR/EwqvMPU8r4XjCm/u8e0wS3hkKTmQs5zzW4bc+kyk7gc2SOyUZPv+el5+lDLQTHmoxnknC7ECou8aRpjLmOn555p7pkaRe5effc+cit2MpZ9sNUNJwvnC3klov6ZXkgaFUzE7/2Gke9wpFFOd0qwa4Mn9IJ6HPd7crB33SheXCZ/M5Tw+wV/FpwauYzNgPjnWYXyrYCzZ21GBfr1XaWTN0a3GVU+PqB7HA9UM+joG2K0/dttJjcoSv/gpOjvHJEg9OEOvi2cpSNnej9HlNSj3uzCbTA769wVSXqzeZOM7JUUYGWVzhkSlWe6TXN1jf5qPLBw3rc91m/Dw4MUJe0B/kVh5J41ovorLXp7dFqx/484AHolTvT8RdiMF/S7Mbk7hvZiA3nLBdEWk4TCk3KCvSnaqRefEwWvM+l/rE4EHgw2jjcd1oi4puxjft5n695GZKGlVcydVqvpTtsprzeIeJjImUC1u1GSPHdWq/4XqjZKsieTERogXiCv+UDCUMp3xRdJ0ZvufWW8Oee2NXC1nCYNIUjqaNJZIXCPESnTsQA7WAbAfWhnh0v/FYHv+StKGnCEd+CvwHC/8QiL96a10AAAAASUVORK5CYII=';

// Add blazing hit effect elements (fire aura around mace head on impact)
const blazeElements = [
  {
    "from": [6.5, 3, 6.5],
    "to": [10.5, 9, 10.5],
    "rotation": {"angle": 0, "axis": "y", "origin": [8, 0, 8]},
    "faces": {
      "north": {"uv": [0, 0, 16, 16], "texture": "#2"},
      "east": {"uv": [0, 0, 16, 16], "texture": "#2"},
      "south": {"uv": [0, 0, 16, 16], "texture": "#2"},
      "west": {"uv": [0, 0, 16, 16], "texture": "#2"},
      "up": {"uv": [0, 0, 16, 16], "texture": "#2"},
      "down": {"uv": [0, 0, 16, 16], "texture": "#2"}
    }
  },
  {
    "from": [7, 3.5, 7],
    "to": [10, 8.5, 10],
    "rotation": {"angle": 0, "axis": "y", "origin": [8, 0, 8]},
    "faces": {
      "north": {"uv": [0, 0, 16, 16], "texture": "#2"},
      "east": {"uv": [0, 0, 16, 16], "texture": "#2"},
      "south": {"uv": [0, 0, 16, 16], "texture": "#2"},
      "west": {"uv": [0, 0, 16, 16], "texture": "#2"},
      "up": {"uv": [0, 0, 16, 16], "texture": "#2"},
      "down": {"uv": [0, 0, 16, 16], "texture": "#2"}
    }
  }
];

model.elements.push(...blazeElements);
model.credit = 'Made with Blockbench - Flame variant with blazing hit effect';

fs.writeFileSync(outputPath, JSON.stringify(model, null, 1));
console.log('Generated:', outputPath);
console.log('Elements:', model.elements.length);
console.log('Textures:', Object.keys(model.textures));