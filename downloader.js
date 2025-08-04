(async () => {
    const WebTorrent = (await import('webtorrent')).default;
    const client = new WebTorrent();

    const MAGNET_URL = 'magnet:?xt=urn:btih:c133efb90218002063e050e45ee83cb2556d32dd&dn=orangemix.vae.pt&tr=udp%3A%2F%2Ftracker.leechers-paradise.org%3A6969&tr=udp%3A%2F%2Ftracker.coppersurfer.tk%3A6969&tr=udp%3A%2F%2Ftracker.opentrackr.org%3A1337&tr=udp%3A%2F%2Fexplodie.org%3A6969&tr=udp%3A%2F%2Ftracker.empire-js.us%3A1337&tr=wss%3A%2F%2Ftracker.btorrent.xyz&tr=wss%3A%2F%2Ftracker.openwebtorrent.com&tr=wss%3A%2F%2Ftracker.webtorrent.dev'

    console.log('Starting torrent download...');

    client.add(MAGNET_URL, { path: './' }, function (torrent) {
        console.log('Torrent:', torrent.name);
        console.log('Size:', (torrent.length / 1024 / 1024).toFixed(2), 'MB');

        // Simple progress tracking
        let lastProgress = -1;
        const progressInterval = setInterval(() => {
            const progress = Math.round(torrent.progress * 100);
            
            if (progress !== lastProgress) {
                console.log(`Progress: ${progress}%`);
                lastProgress = progress;
            }
        }, 1000);

        torrent.on('done', function () {
            clearInterval(progressInterval);
            console.log('Download completed!');
        });

        torrent.on('error', (err) => {
            console.error('Error:', err.message);
            clearInterval(progressInterval);
        });
    });

    client.on('error', (err) => {
        console.error('Client error:', err.message);
    });
})();