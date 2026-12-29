/* 강의 화면(view.html) 전용: 강의 HTML에 들어 있던 큰 첨부(ZIP)를 버튼을 누를 때만 받는다.
 * 빌드가 view.html에서 첨부 내용을 비우고 data-kit을 남긴다. 원본 download.html에는 그대로 있다. */
(function () {
  var original = window.downloadKit;
  var pending = false;
  window.downloadKit = async function () {
    var slot = document.querySelector('script[data-kit]');
    if (slot.textContent.trim()) return original();
    if (pending) return;
    pending = true;
    try {
      window.toast('ZIP을 받는 중입니다. 잠시 기다려 주세요.');
      var response = await fetch('download.html');
      if (!response.ok) throw new Error('HTTP ' + response.status);
      var text = await response.text();
      var start = text.indexOf('id="' + slot.id + '">');
      if (start < 0) throw new Error('첨부 없음');
      start = text.indexOf('>', start) + 1;
      slot.textContent = text.slice(start, text.indexOf('<', start));
      original();
    } catch (error) {
      window.toast('ZIP을 받지 못했습니다. 위쪽 메뉴의 HTML 받기를 이용해 주세요.');
    } finally {
      pending = false;
    }
  };
})();
