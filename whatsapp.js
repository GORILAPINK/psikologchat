const { Client, LocalAuth } = require('whatsapp-web.js');
const qrcode = require('qrcode-terminal');
const axios = require('axios');

const client = new Client({
    authStrategy: new LocalAuth(),
    webVersionCache: {
        type: 'remote',
        remotePath: 'https://raw.githubusercontent.com/wppconnect-team/wa-version/main/html/2.2412.54.html',
    },
    puppeteer: {
        executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
        headless: true, // Ubah ke false jika ingin melihat browsernya
        args: [
            '--no-sandbox',
            '--disable-setuid-sandbox',
            '--disable-dev-shm-usage',
            '--no-first-run',
            '--no-zygote',
            '--disable-gpu',
        ],
    }
});

// Hanya memunculkan Barcode di terminal
client.on('qr', (qr) => {
    console.clear();
    console.log('👉 SCAN BARCODE UNTUK AKTIFKAN BOT:');
    qrcode.generate(qr, { small: true });
});

client.on('ready', () => {
    console.log('✅ BOT PSIKOLOG AKTIF (Hanya Balas Chat Pribadi)');
});

// LOGIKA UTAMA: Hanya Balas Pesan
client.on('message', async msg => {
    // FILTER KETAT: 
    // 1. Bukan pesan dari Grup (@g.us)
    // 2. Bukan pesan dari Status/Story (@broadcast)
    if (msg.from.includes('@g.us') || msg.from.includes('@broadcast')) {
        return;
    }
    try {
        console.log(`[Chat Masuk] ${msg.from}: ${msg.body}`);

        // Teruskan ke Python
        const response = await axios.post('http://127.0.0.1:5000/tanya', {
            pesan: msg.body,
            nomor: msg.from
        });

        // Balas langsung
        await msg.reply(response.data.jawaban);

    } catch (error) {
        console.error('❌ Server Python tidak merespon.');
    }
});
client.initialize();