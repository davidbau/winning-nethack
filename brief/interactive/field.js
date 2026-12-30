(() => {
  const { data: D, config } = JSON.parse(
    document.getElementById("field-data").textContent,
  );
  const names = {
    health: "Drinks at full HP",
    pair: "Main hand with saber",
    dip: "Scrolls and potions",
    labels: "Scroll labels",
    bless: "Potions",
    marker: "Scroll requests",
    armor: "Armor",
    weapon: "Weapons",
    pack: "Carried",
    belt: "Outside bags",
    blessed: "Carried blessed",
    water: "Made into water",
    mix: "Alchemy",
    ready: "Ready",
    list: "Final list",
    gone: "Forgotten",
    cast: "Cast signals",
    learn: "Learned",
    refresh: "Reread",
  };
  const el = (tag, txt, cls) => {
    let e = document.createElement(tag);
    if (txt != null) e.textContent = txt;
    if (cls) e.className = cls;
    return e;
  };
  function menu(label, items) {
    const m = el("select");
    m.setAttribute("aria-label", label);
    for (let s of items) m.add(new Option(names[s] || s, s));
    return m;
  }
  const pct = (n, d) => Math.round((100 * n) / d) + "%";
  for (const [id, c] of Object.entries(config)) {
    const root = document.getElementById("wn-" + id);
    if (!root) continue;
    root.classList.add("live");
    const box = root.querySelector(".panel"),
      ctl = el("div", null, "controls"),
      view = menu("Measure", c.views),
      sort = menu("Rank by", []),
      era = menu("Turns", ["All turns", "1–5000", "5001–20000", "after 20000"]),
      q = el("input");
    q.type = "search";
    q.placeholder = "Filter by name";
    q.setAttribute("aria-label", "Filter by name");
    const legend = el("div", "", "key"),
      rows = el("div", null, "rows"),
      pager = el("div", null, "pager"),
      prev = el("button", "← Prev"),
      next = el("button", "Next →"),
      status = el("span", null, "small"),
      foot = el("div", null, "foot"),
      close = el("button", "Close ↑");
    status.setAttribute("aria-live", "polite");
    pager.append(prev, next, status, close);
    ctl.append(view, sort, era, q);
    box.replaceChildren(ctl, legend, rows, pager, foot);
    let start = 0;
    const size = 6;
    function reset() {
      const typ = view.value;
      sort.replaceChildren();
      const opts = ["Events", "Games", "Accounts"];
      if (["dip", "labels"].includes(typ))
        opts.splice(0, 3, "Dips", "Games", "Accounts", "Pile size", "Single dips %");
      if (["pack", "belt", "blessed", "ready", "list", "gone"].includes(typ))
        opts.splice(0, 1, "Share of wins");
      if (typ === "armor") opts.push("Worn at end");
      if (["health", "pair"].includes(typ))
        opts.splice(0, opts.length, "Share");
      sort.hidden = opts.length === 1;
      for (let o of opts) sort.add(new Option(o, o));
      sort.value =
        typ === c.views[0]
          ? c.sort
          : opts.includes("Share of wins")
            ? "Share of wins"
            : "Games";
      era.hidden = typ !== "cast";
      era.selectedIndex = 0;
      q.value = "";
      start = 0;
      draw();
    }
    function draw() {
      const typ = view.value,
        key = typ === "cast" && era.selectedIndex ? era.value : typ,
        unit = sort.value;
      const batch = unit === "Pile size",
        single = unit === "Single dips %",
        worn = unit === "Worn at end",
        end = unit === "Share of wins";
      const share = unit === "Share";
      const val = (r) =>
        share
          ? r[1] / r[2]
          : batch
            ? r[4]
            : single
              ? r[7] / r[1]
              : worn
                ? r[10] / r[9]
                : end
                  ? r[2] / 383
                  : r[{ Events: 1, Dips: 1, Games: 2, Accounts: 3 }[unit]];
      const all = D[key]
        .filter((r) => (!worn || r[9] > 0) && (!single || r[7] != null))
        .sort(
          (a, b) =>
            val(b) - val(a) ||
            b[2] - a[2] ||
            b[1] - a[1] ||
            a[0].localeCompare(b[0]),
        );
      const filtered = all.filter((r) =>
        r[0].toLowerCase().includes(q.value.trim().toLowerCase()),
      );
      const max =
        share || single || worn || end
          ? 1
          : Math.max(1, ...all.map((r) => (batch ? r[6] : val(r))));
      legend.textContent = share
        ? typ === "pair"
          ? "Main weapon in the 107 wins with an off-hand silver saber"
          : "At full HP / matched drinks in winning recordings"
        : batch
          ? "Bar spans the middle half of piles · the number marks the median"
          : worn
            ? "Same type worn at the end / games with comparable gear · Check the denominator for rare items"
            : single
              ? "Share of dips with only one scroll"
              : unit +
                " · " +
                (end
                  ? "383 ascensions"
                  : unit === "Events" || unit === "Dips"
                    ? "observed in winning games"
                    : "distinct per row");
      rows.replaceChildren();
      for (const r of filtered.slice(start, start + size)) {
        const row = el("div", null, "row"),
          label = el("span", r[0]),
          track = el("span", null, "track"),
          fill = el("i"),
          v = val(r);
        const extra = share
          ? r[1] + " of " + r[2] + (typ === "pair" ? " games" : " drinks")
          : batch
            ? r[1] + " dips · " + r[2] + " games"
            : single
              ? r[7] + " of " + r[1] + " dips"
              : worn
                ? r[10] + " of " + r[9] + " games"
                : (r[1] ? r[1] + " events · " : "") +
                  r[2] +
                  " games · " +
                  r[3] +
                  " accounts";
        label.append(el("span", extra, "small"));
        track.append(fill);
        fill.style.width = (100 * (batch ? r[6] - r[5] : v)) / max + "%";
        if (batch) {
          fill.style.left = (100 * r[5]) / max + "%";
          const tick = el("em");
          tick.style.left = (100 * v) / max + "%";
          tick.append(el("span", v));
          track.append(tick);
        }
        row.append(
          label,
          track,
          el(
            "b",
            share || end || single || worn
              ? pct(v, 1)
              : batch
                ? r[5] + "–" + r[6]
                : v.toLocaleString("en-US"),
          ),
        );
        rows.append(row);
      }
      const n = filtered.length;
      prev.disabled = !start;
      next.disabled = start + size >= n;
      prev.hidden = next.hidden = n <= size;
      status.textContent = n
        ? start + 1 + "–" + Math.min(start + size, n) + " of " + n
        : "No matches. Clear the filter.";
      foot.textContent = {
        health:
          "HP shown at the drink prompt. The same player may drink several times.",
        pair: "The final inventory and handedness determine the two weapons.",
        cast: "A casting prompt followed by a recognizable effect. Silent spells and misses can be missed. Turn windows have different coverage.",
        learn:
          "Messages for learning a new spell. Starting spells are excluded.",
        refresh: "Explicit messages about refreshing or restoring knowledge.",
        ready: "Remembered with no more than 30% failure in the final outfit.",
        gone: "Listed as forgotten at the end.",
        list: "Includes forgotten and starting spells.",
        marker:
          "Exact prompt text. A writing request can fail or be cancelled.",
        armor:
          "Read-linked glows. A matching final type could be a replacement.",
        weapon:
          "Read-linked glows grouped by displayed name. A stack counts once.",
        mix: "Named attempts in either order. Mixing can explode.",
        water: "Named second dilutions near a dip prompt.",
        labels:
          "Player labels and unidentified scrolls are separate from identified items.",
        dip: "One dip blesses a whole pile, scrolls or potions. Player labels have a separate view. Potion rows come from the holy-water dip tally and are counted separately from the scroll rows.",
        bless:
          "One observation per visible blessing of an identified potion stack.",
        pack: "Includes the contents of bags.",
        belt: "Only loose bottles in the main inventory.",
        blessed: "At least one blessed bottle of this type, including bags.",
      }[typ];
    }
    view.hidden = c.views.length === 1;
    view.onchange = reset;
    sort.onchange =
      era.onchange =
      q.oninput =
        () => {
          start = 0;
          draw();
        };
    prev.onclick = () => {
      start -= size;
      draw();
    };
    next.onclick = () => {
      start += size;
      draw();
    };
    if (root.classList.contains("solo")) close.hidden = true;
    else {
      close.onclick = () => {
        root.open = false;
        root.querySelector("summary").focus();
      };
      root.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && root.open && !q.value) close.click();
      });
    }
    reset();
  }
})();
