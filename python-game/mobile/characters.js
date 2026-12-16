// Each range is an original PPL1 record. Keep the game's parser and its
// individual files for browsers without streaming gzip or a failed download.
const heroUrls = PACK_URLS;
const heroIndex = PACK_INDEX;
const heroPacks = new Map();

async function fetchHeroes(group) {
  const response = await fetch(heroUrls[group]);
  if (!response.ok) throw new Error("Character download failed " + response.status);
  const stream = response.body.pipeThrough(new DecompressionStream("gzip"));
  return new Response(stream).arrayBuffer();
}

async function readHero(path) {
  const range = heroIndex[path];
  if (!range || typeof DecompressionStream === "undefined") return th(path);
  const [group, start, end] = range;
  if (!heroPacks.has(group)) {
    heroPacks.set(group, fetchHeroes(group).catch(error => {
      console.warn("Retrying individual characters", error);
      return null;
    }));
  }
  const data = await heroPacks.get(group);
  if (data) {
    try {
      return Qm(data.slice(start, end));
    } catch (error) {
      console.warn("Retrying character", path, error);
    }
  }
  return th(path);
}
