
const https = require('https');

const API_KEY = 'AIzaSyAUmhiM8Uc_tNOrItkHmYVZ9M2OpV10DtA';
const url = `https://generativelanguage.googleapis.com/v1beta/models?key=${API_KEY}`;

https.get(url, (res) => {
    let data = '';
    res.on('data', (chunk) => data += chunk);
    res.on('end', () => {
        try {
            const json = JSON.parse(data);
            if (json.models) {
                const fs = require('fs');
                fs.writeFileSync('models_clean.json', JSON.stringify(json.models, null, 2));
                console.log("Wrote models to models_clean.json");
            } else {
                console.log("ERROR:", json);
            }
        } catch (e) {
            console.log("PARSE ERROR:", data.slice(0, 100));
        }
    });
}).on('error', (e) => {
    console.error(e);
});
