/* 차례 페이지의 '제목에서 찾기'. 적은 말이 모두 들어간 글만 남긴다. */
(() => {
  const box = document.querySelector('.nh-find');
  if (!box) return;
  const input = box.querySelector('input');
  const status = box.querySelector('p');
  const parts = [...document.querySelectorAll('.nh-part')];
  box.hidden = false;
  const run = () => {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    let count = 0;
    parts.forEach((part) => {
      const rows = [...part.querySelectorAll('.nh-list li')];
      let shown = 0;
      rows.forEach((li) => {
        const text = li.textContent.toLowerCase();
        const hit = words.every((w) => text.includes(w));
        li.hidden = !hit;
        if (hit) shown += 1;
      });
      // 노션처럼 다른 차례로 보내는 칸은 칸 이름으로 찾는다.
      const own = !rows.length && words.every((w) => part.textContent.toLowerCase().includes(w));
      part.hidden = words.length > 0 && !shown && !own;
      count += shown;
    });
    status.textContent = !words.length ? '' : count ? `아래에 ${count}편이 있다.` : '맞는 글이 없다. 다른 말로 찾아본다.';
  };
  input.addEventListener('input', run);
  run();
})();
