// HOA site video cards: loads captions, keeps one video playing at a time, and gives phones the tall cut.
// Captions live beside this file in captions/<data-captions>.vtt. The tall cuts share the wide cuts' timing.
(function () {
  var base = document.currentScript.src.replace(/[^/]*$/, '') + 'captions/';
  var phone = window.matchMedia('(max-width: 767px)').matches;
  // data-captions name -> GHL Media Storage id of the 1080x1920 cut. A video that is not listed stays wide.
  var tall = {
  };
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
    var id = phone && tall[video.dataset.captions];
    if (id) {
      // Set src on the video itself: calling load() would ignore preload="none" and fetch all eight at once.
      video.src = 'https://files.leadconnectorhq.com/file/' + id + '/owner-portal-' + video.dataset.captions + '-phone.mp4';
      // The card keeps its wide poster until the owner presses play, so the list stays short.
      video.addEventListener('play', function () {
        video.style.aspectRatio = '9/16';
        video.scrollIntoView({ block: 'center', behavior: 'smooth' });
      }, { once: true });
    }
    video.addEventListener('play', function () {
      videos.forEach(function (other) { if (other !== video) other.pause(); });
    });
  });
})();
