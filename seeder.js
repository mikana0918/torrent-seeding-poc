(async () => {
  const WebTorrent = (await import('webtorrent')).default;

  const FILES = ["orangemix.vae.pt"];

  const client = new WebTorrent();

  client.seed(FILES, torrent => {
    console.log("Client is seeding:");
    console.log("Magnet URI:", torrent.magnetURI);
  });
})();