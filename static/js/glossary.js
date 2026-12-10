(() => {
    const search = document.querySelector("#glossarySearch");
    const category = document.querySelector("#glossaryCategory");
    const cards = [...document.querySelectorAll("[data-term-card]")];
    const empty = document.querySelector("[data-glossary-empty]");
    const count = document.querySelector("[data-glossary-count]");
    if (!search || !category || !cards.length) return;

    function update() {
        const query = search.value.trim().toLocaleLowerCase("uz-UZ");
        const selectedCategory = category.value;
        let visible = 0;

        cards.forEach((card) => {
            const matchesQuery = card.dataset.search.toLocaleLowerCase("uz-UZ").includes(query);
            const matchesCategory = selectedCategory === "all" || card.dataset.category === selectedCategory;
            const show = matchesQuery && matchesCategory;
            card.hidden = !show;
            if (show) visible += 1;
        });

        empty.hidden = visible !== 0;
        count.textContent = `${visible} ta atama ko‘rsatilmoqda`;
    }

    search.addEventListener("input", update);
    category.addEventListener("change", update);
    update();
})();
