<img src="./assets/night.svg" width="100%" alt="Felipe Srutkoske — Software Engineer" />

<p align="center">
  <strong>Open to backend and full-stack roles</strong> · Campo Mourão, Brazil
</p>
<p align="center">
  <a href="https://felipesrutkoske.dev"><strong>Portfolio ↗</strong></a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/felipesrutkoske/"><strong>LinkedIn ↗</strong></a> &nbsp; · &nbsp;
  <a href="mailto:srutkoske.felipe@gmail.com"><strong>Email ↗</strong></a>
</p>

I’m Felipe. I build APIs and local-first apps in **Go** and **TypeScript**, and desktop tools for Linux in **Rust**. I like working on the details people notice when software gets them wrong, like a missing cent on a shared bill or a Git diff buried under metadata.

## `~/projects` &nbsp; Selected work

### [Skatt ↗](https://github.com/FelipeSrutkoske/Skatt) &nbsp; · &nbsp; Shared credit card bills

**How do you split R$100 three ways?** Skatt stores money as integer cents and assigns the remainder deterministically. The shares always add up to the original charge.

```text
R$ 100.00  ─┬─  R$ 33.34
            ├─  R$ 33.33
            └─  R$ 33.33
```

A single Go executable serves the REST API and the embedded React app. Financial records stay on the user's machine in SQLite.

<details>
<summary><strong>Behind the import · Two identical charges can both be real</strong></summary>

Two rides on the same day can cost exactly the same amount. Deduplicating by date, merchant and price could silently drop one of them. Skatt identifies each entry by its statement and line position, so both rides survive the import.

</details>

### [Ygg ↗](https://github.com/FelipeSrutkoske/Ygg) &nbsp; · &nbsp; Git in the terminal

Ygg opens straight to the working tree and gives most of the screen to the diff. I built it in **Go** so I could review changes, switch between files and read the surrounding code without leaving the terminal.

### [Look4 ↗](https://github.com/FelipeSrutkoske/look4) &nbsp; · &nbsp; URL inspection for GNOME

Where does a shortened link actually go? Look4 follows redirects and shows the final destination alongside a VirusTotal report in a native **Rust** and **GTK4** app.

### [TrackIt ↗](https://github.com/FelipeSrutkoske/TCC_TrackIt) &nbsp; · &nbsp; Delivery tracking

Dispatchers assign deliveries in **Next.js**. Drivers use **React Native** to record the drop-off location and collect a signature. A **NestJS** API keeps both views in sync with the delivery record in **MySQL**.

---

`~/felipe ❯` &nbsp; [Browse all repositories](https://github.com/FelipeSrutkoske?tab=repositories) &nbsp; · &nbsp; [Get in touch](mailto:srutkoske.felipe@gmail.com)
