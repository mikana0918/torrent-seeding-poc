(async () => {
    const WebTorrent = (await import('webtorrent')).default;
    const client = new WebTorrent();

    const MAGNET_URL = 'magnet:?xt=urn:btih:c133efb90218002063e050e45ee83cb2556d32dd&dn=orangemix.vae.pt&tr=udp%3A%2F%2Ftracker.leechers-paradise.org%3A6969&tr=udp%3A%2F%2Ftracker.coppersurfer.tk%3A6969&tr=udp%3A%2F%2Ftracker.opentrackr.org%3A1337&tr=udp%3A%2F%2Fexplodie.org%3A6969&tr=udp%3A%2F%2Ftracker.empire-js.us%3A1337&tr=wss%3A%2F%2Ftracker.btorrent.xyz&tr=wss%3A%2F%2Ftracker.openwebtorrent.com&tr=wss%3A%2F%2Ftracker.webtorrent.dev'

    client.add(MAGNET_URL, torrent => {
        // Got torrent metadata!
        console.log('Client is downloading:', torrent.infoHash)

        for (const file of torrent.files) {
            document.body.append(file.name)
        }
    })
})();