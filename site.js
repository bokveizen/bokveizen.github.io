const $ = (s) => document.querySelector(s),
  all = (s) => [...document.querySelectorAll(s)];
const theme = $("#theme"),
  menu = $("#menu"),
  links = $("#links"),
  root = document.documentElement;
theme.hidden = menu.hidden = false;
function dark() {
  return getComputedStyle(root).colorScheme === "dark";
}
function mode() {
  theme.setAttribute("aria-pressed", dark());
}
mode();
matchMedia("(prefers-color-scheme: dark)").addEventListener("change", mode);
theme.onclick = () => {
  root.dataset.theme = dark() ? "light" : "dark";
  try {
    localStorage.theme = root.dataset.theme;
  } catch {}
  mode();
};
function toggle(open) {
  menu.setAttribute("aria-expanded", open);
}
menu.onclick = () => toggle(menu.getAttribute("aria-expanded") === "false");
document.addEventListener("click", (e) => {
  if (!menu.contains(e.target)) toggle(false);
});
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
    toggle(false);
    menu.focus();
  }
});
$("nav").onfocusout = (e) => {
  if (!$("nav").contains(e.relatedTarget)) toggle(false);
};
if ($("#publications")) {
  const sections = all("main>section[id]");
  function active() {
    let id =
      sections.filter((s) => s.getBoundingClientRect().top < 115).pop()?.id ||
      "about";
    if (id === "news") id = "about";
    if (id === "research-experience") id = "education";
    for (const a of links.children)
      if (a.hash === "#" + id) a.setAttribute("aria-current", "location");
      else a.removeAttribute("aria-current");
  }
  active();
  addEventListener("scroll", active, { passive: true });
  const [type, year] = all("select"),
    query = $("input"),
    clear = $("#clear");
  const normalize = (s) =>
    s.toLowerCase().normalize("NFD").replace(/\p{M}/gu, "");
  const papers = all("article").map((el) => [
    el,
    normalize(el.textContent + " " + el.dataset.search),
  ]);
  function filter() {
    let n = 0;
    const words = normalize(query.value.trim()).split(/\s+/);
    for (const [el, text] of papers) {
      el.hidden = !!(
        (type.value && type.value !== el.dataset.type) ||
        (year.value && year.value !== el.parentNode.dataset.year) ||
        !words.every((w) => text.includes(w))
      );
      if (!el.hidden) n++;
    }
    for (const y of all(".year"))
      y.hidden = !y.querySelector("article:not([hidden])");
    $("output").textContent = n
      ? n + " work" + (n === 1 ? "" : "s")
      : "No matches. Try another term or clear filters.";
  }
  function reset() {
    type.value = year.value = query.value = "";
    filter();
  }
  clear.onclick = () => {
    reset();
    query.focus();
  };
  $(".filters").oninput = filter;
  $(".filters").hidden = false;
  filter();
  function reveal() {
    const hash = location.hash.slice(1);
    if (
      [
        "languages",
        "favorite-music",
        "italian-language",
        "ea4f17bb-280d-43c6-b700-74c7b2628cdf",
        "c2f638f9-9cae-4345-aae8-2b10033cd1e0",
        "20203e87-3239-4221-935a-e1c1265bac39",
        "3d7c9991-37d1-4009-9640-c3d6c2780de2",
      ].includes(hash)
    )
      location.replace("beyond.html#" + hash);
    const target = document.getElementById(hash);
    if (target?.closest("[hidden]")) {
      reset();
      target.scrollIntoView();
    }
  }
  reveal();
  addEventListener("hashchange", reveal);
  const dialog = $("dialog");
  function copy(button, source) {
    button.hidden = false;
    const original = button.innerHTML;
    button.title = "Copy BibTeX";
    button.setAttribute("aria-live", "polite");
    button.onclick = async () => {
      const text = source.querySelector("pre").textContent;
      try {
        await navigator.clipboard.writeText(text);
        button.innerHTML = '<span style="font-size:14px">Copied!</span>';
        setTimeout(() => (button.innerHTML = original), 1800);
      } catch {
        prompt("Copy this citation", text);
      }
    };
  }
  for (const [el] of papers) {
    const content = el.querySelector("template").content;
    copy(el.querySelector(".copy"), content);
    el.querySelector(".bib").onclick = (e) => {
      if (e.ctrlKey || e.metaKey) return;
      e.preventDefault();
      $("dialog div").replaceChildren(content.cloneNode(true));
      dialog.showModal();
    };
  }
  copy($("dialog .copy"), dialog);
} else if ($(".personal"))
  $('a[href="beyond.html"]').setAttribute("aria-current", "page");
