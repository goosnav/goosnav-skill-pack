// Use the same artwork for the repeat and the download, even when opened from disk.
const serializer = new XMLSerializer();
for (const figure of document.querySelectorAll("figure")) {
  const tile = figure.querySelector("svg").cloneNode(true);
  tile.removeAttribute("class");
  const url = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(serializer.serializeToString(tile));
  figure.querySelector(".repeat").style.backgroundImage = `url("${url}")`;
  const link = figure.querySelector("a[download]");
  link.href = url;
  link.hidden = false;
}
