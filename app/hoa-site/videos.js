// HOA site video cards: loads captions, keeps one video playing at a time, and gives phones the tall cut.
// Captions live beside this file in captions/<data-captions>.vtt. The tall cuts share the wide cuts' timing.
(function () {
  var base = document.currentScript.src.replace(/[^/]*$/, '') + 'captions/';
  var phone = window.matchMedia('(max-width: 767px)');
  // data-captions name -> GHL Media Storage id of the 1080x1920 cut. A video that is not listed stays wide.
  var tall = {
    'getting-started': '6b2d8c616ba147edf94b51a8',
    'trouble-signing-in': '6b2d8c5b39728eea04830ae1',
    'report-a-common-area-problem': '6b2d8c612af8f74da2f94426',
    'check-your-balance': '6b2dcd730d9ed86d4b0eedfe',
    'make-a-one-time-payment': '6b2d8c627a4d749673a74fe2',
    'add-a-bank-account-or-card': '6b2d8c76aa436869efd4f2a2',
    'set-up-change-or-stop-auto-pay': '6b2d8c7668321c455a7341d1',
    'find-your-documents': '6b2d78bb49195ed203d3ee51',
    'update-your-personal-information': '6b2dc6c62af8f74da2fdd1a3'
  };
  var videos = Array.prototype.slice.call(document.querySelectorAll('.hs video[data-captions]'));
  videos.forEach(function (video) {
    // Each card can be linked to directly, for example /videos#check-your-balance.
    var card = video.closest('li') || video;
    card.id = video.dataset.captions;
    card.style.scrollMarginTop = '24px';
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
    var id = tall[video.dataset.captions];
    if (id) {
      var wideSrc = video.querySelector('source').src;
      var tallSrc = 'https://files.leadconnectorhq.com/file/' + id + '/owner-portal-' + video.dataset.captions + '-phone.mp4';
      var started = false;
      // Set src on the video itself: calling load() would ignore preload="none" and fetch them all at once.
      var pick = function () {
        if (started) return;
        var src = video.getAttribute('src');
        if (phone.matches) { if (src !== tallSrc) video.src = tallSrc; }
        else if (src && src !== wideSrc) video.src = wideSrc;
      };
      pick();
      // A page the browser is not drawing yet (a background tab) can report the wrong width here, and its
      // change event can be skipped. Check again when the page has loaded, is resized or is first shown.
      phone.addEventListener('change', pick);
      window.addEventListener('load', pick);
      window.addEventListener('resize', pick);
      document.addEventListener('visibilitychange', pick);
      // The card keeps its wide poster until the owner presses play, so the list stays short.
      video.addEventListener('play', function () {
        started = true;
        if (video.getAttribute('src') !== tallSrc) return;
        video.style.aspectRatio = '9/16';
        video.scrollIntoView({ block: 'center' });
      }, { once: true });
    }
    video.addEventListener('play', function () {
      videos.forEach(function (other) { if (other !== video) other.pause(); });
    });
  });
  // The cards get their ids after the browser has looked for the link's target, so go there now, and once more
  // when images and fonts have settled, unless the owner has started scrolling.
  function goToLinked() {
    var target = videos.filter(function (video) { return '#' + video.dataset.captions === location.hash; })[0];
    if (target) (target.closest('li') || target).scrollIntoView({ block: 'start' });
  }
  var moved = false;
  ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function (type) {
    window.addEventListener(type, function () { moved = true; }, { once: true, passive: true });
  });
  goToLinked();
  window.addEventListener('load', function () { if (!moved) goToLinked(); });
})();
