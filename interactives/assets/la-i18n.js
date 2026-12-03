/* Language switch for the Minh hoạ pages: add ?lang=en to the URL for the English UI. */
(function () {
  var lang = new URLSearchParams(location.search).get('lang');
  if (lang !== 'en') return;
  var s = document.currentScript, base = s && s.src ? s.src.replace(/[^\/]*$/, '') : '../assets/';
  document.write('<script src="' + base + 'la-i18n-en.js"><\/script>');
})();
