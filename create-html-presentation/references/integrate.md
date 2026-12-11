# Integrating the HTML into the project

After the HTML file is built, ask once (in the person's language), for example:
"Mau saya pasang juga di aplikasinya? Misalnya menu Dokumentasi yang membuka file ini." / "Should I also add it to the app, for example a Documentation menu that opens this file?"

Only in Claude Code with a repository. Skip in claude.ai chat, and skip when the person already said no.

If yes:

1. Work on a new branch (`docs/html-manual`, `feat/presentation-page`, or the repo's naming style). Never commit to the default branch directly and never merge.
2. Follow the project's own conventions: code style, commit message format, file layout, existing auth and routing patterns. Read `CLAUDE.md`/`CONTRIBUTING` first.
3. Make the smallest change that fits the app. Ship the HTML file as a static asset; do not convert it into framework components.
4. Make sure packaging includes the file (publish/copy rules, `MANIFEST.in`/`package_data`, `files` in package.json, `.csproj` `<Content CopyToPublishDirectory>`, Docker `COPY`, installer file lists).
5. Build and run the project's tests or at least compile/lint.
6. Commit, push and open a pull request (draft if the repo supports it) that explains what was added and how to open it. Tell the person the PR link. Leave merging to them.

## Detect the project type

| Signals | Type |
|---|---|
| ASP.NET Core / Blazor (`Program.cs` with `WebApplication`, `wwwroot/`), Express/Fastify/Koa, Next.js/Nuxt/Vite/React/Vue/Svelte (`pages/`, `app/`, `src/routes`), Django/Flask/FastAPI, Laravel, Rails, Go `net/http`/Gin/Echo, Spring Boot | Web app |
| argparse/click/typer, commander/yargs/oclif, cobra, clap, System.CommandLine, a `bin` entry, bash or PowerShell scripts with a menu | CLI / script |
| WinForms, WPF, Avalonia, MAUI, Electron, Tauri, Qt/PySide, Swing/JavaFX, Flutter desktop | Desktop app |

## Web app

Serve the file as a static page and link it from the navigation, for example `/docs` (documentation), `/presentasi` or `/presentation` (deck), `/demo`.

- Put the file where the framework serves static files: `wwwroot/` (ASP.NET), `public/` (Next/Vite/Express static), `static/` (Django/Flask/FastAPI `StaticFiles`), `public/` (Laravel/Rails).
- Add a clean route if the framework needs one (`app.MapGet("/docs", ...)` returning the file, `app.get('/docs', res.sendFile(...))`, a Next.js rewrite, a Django `TemplateView`/`FileResponse`). Keep it behind the same auth as the rest of the app unless the person says it should be public.
- Add a menu item in the existing nav component, with the app's icon style.
- When a deck is served from the app's own origin, demo mode (D) shows the live app inside the slides automatically. Set `demo_url` to the app's URL or leave it empty so the deck uses its own origin.
- Camera: browsers allow it only on HTTPS or localhost. If the app runs on plain http on an internal address, the deck shows a help overlay; mention this to the person.

## CLI or script

Add an entry that opens the HTML in the default browser:

- A flag or subcommand: `--docs`, `docs`, `help --html`, or `presentation`.
- If the tool has an interactive menu, add a menu item ("Open documentation").
- Ship the HTML next to the program (package data) and resolve its path relative to the installed program, not the current directory.

Opening the default browser:

| Language | Code |
|---|---|
| Python | `import webbrowser, pathlib; webbrowser.open(pathlib.Path(__file__).with_name("documentation.html").resolve().as_uri())` (with package data, use `importlib.resources.files(pkg) / "documentation.html"`) |
| Node | `const {exec}=require('child_process'); const p=path.join(__dirname,'documentation.html'); exec(process.platform==='win32'?`start "" "${p}"`:process.platform==='darwin'?`open "${p}"`:`xdg-open "${p}"`)` or the `open` package if it is already a dependency |
| Go | `exec.Command` with `rundll32 url.dll,FileProtocolHandler` (windows), `open` (darwin), `xdg-open` (linux) |
| .NET | `Process.Start(new ProcessStartInfo(path) { UseShellExecute = true });` |
| Rust | the `open` crate if present, else `std::process::Command` per OS as above |
| Bash | `xdg-open "$DIR/documentation.html" 2>/dev/null \|\| open "$DIR/documentation.html"` |
| PowerShell | `Start-Process (Join-Path $PSScriptRoot 'documentation.html')` |

Print the path too, for headless servers where no browser opens.

## Desktop app

Add a Help menu item ("Documentation", "User manual", "Presentation") that opens the bundled HTML in the default browser:

| Framework | Code |
|---|---|
| WinForms / WPF | `Process.Start(new ProcessStartInfo(Path.Combine(AppContext.BaseDirectory, "docs", "documentation.html")) { UseShellExecute = true });` |
| Avalonia | `await TopLevel.GetTopLevel(this)!.Launcher.LaunchUriAsync(new Uri(path))` (or `LaunchFileInfoAsync`) |
| MAUI | `await Launcher.Default.OpenAsync(new OpenFileRequest { File = new ReadOnlyFile(path) })` |
| Electron | `shell.openPath(path.join(process.resourcesPath, 'documentation.html'))` (add the file to `extraResources`) |
| Tauri | the opener plugin: `openPath(path)`; add the file to `bundle.resources` |
| Qt / PySide | `QDesktopServices.openUrl(QUrl.fromLocalFile(path))` |
| Java | `Desktop.getDesktop().browse(file.toURI())` |

Make sure the installer or publish step copies the file (for .NET: `<Content Include="docs\documentation.html" CopyToOutputDirectory="PreserveNewest" />`).
