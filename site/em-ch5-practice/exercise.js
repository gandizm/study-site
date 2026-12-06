'use strict';
(() => {
  const button = document.querySelector('#expand');
  const lessons = Array.from(document.querySelectorAll('details.lesson'));
  if (button && lessons.length) {
    const allOpen = () => lessons.every(lesson => lesson.open);
    const syncButton = () => {
      button.textContent = allOpen() ? '收起全部讲解' : '展开全部讲解';
    };

    for (const lesson of lessons) lesson.addEventListener('toggle', syncButton);
    button.addEventListener('click', () => {
      const open = !allOpen();
      for (const lesson of lessons) lesson.open = open;
      syncButton();
    });
    syncButton();
  }

  document.querySelector('#print')?.addEventListener('click', () => window.print());
})();
