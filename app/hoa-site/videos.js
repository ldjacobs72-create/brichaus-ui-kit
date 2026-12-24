// HOA site video cards: loads captions and keeps one video playing at a time.
// Captions live beside this file in captions/<data-captions>.vtt.
(function () {
  var base = document.currentScript.src.replace(/[^/]*$/, '') + 'captions/';
  var videos = Array.prototype.slice.call(document.querySelectorAll('.hs video[data-captions]'));
  videos.forEach(function (video) {
    // A track must be same-origin unless the video itself is loaded with CORS, so pass it as a blob.
    fetch(base + video.dataset.captions + '.vtt')
      .then(function (r) { if (!r.ok) throw new Error('captions ' + r.status); return r.blob(); })
      .then(function (blob) {
        var track = document.createElement('track');
        track.kind = 'captions';
        track.srclang = 'en';
        track.label = 'English';
        track.src = URL.createObjectURL(new Blob([blob], { type: 'text/vtt' }));
        video.appendChild(track);
      })
      .catch(function (e) { console.warn(e); });
    video.addEventListener('play', function () {
      videos.forEach(function (other) { if (other !== video) other.pause(); });
    });
  });
})();
