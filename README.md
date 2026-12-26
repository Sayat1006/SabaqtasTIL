# SABAQTAS Тіл

Қазақ тілі мен қазақ әдебиеті мұғалімдеріне арналған сайт: ҚМЖ, слайд, жұмыс парағы, БЖБ және сабақ өткізетін тақта. Физика сайтынан бөлек: өз коды, дерекқоры, жазылымы.

| Қалта | Не бар |
|---|---|
| `web/` | сайт (React + Vite) |
| `api/` | Vercel функциялары: `download.js` (файл беру, рұқсат, шек), `ai.js` (көмекші) |
| `supabase/` | дерекқор миграциялары мен функциялар (`account`, `telegram`) |
| `materials/` | жабық файлдар (тек `api/download` арқылы беріледі) |
| `public/` | ашық файлдар: сурет, тақырыптар тізімі, тіркелусіз үлгілер |
| `ulgi/` | материалдың түпнұсқасы, тексеру тізімдері, генераторлар |
| `tools/` | `ktzh.py` (ҚТЖ → тізім), `publish.py` (материалды сайтқа шығару), `lessons.py`, `ktzh_docx.py` |

## Тексеру
```bash
npm --prefix web ci && npm --prefix web run typecheck && npm --prefix web test && npm --prefix web run build
node --test tests/*.test.js
bash tests/db_test.sh      # жергілікті Postgres керек
```

## Жаңа сабақ қосу
1. `ulgi/_src/` ішінде `ad01.py` үлгісімен модуль жазып (SLIDES, KM, WS, CHECK), `build.py` мен `tools/publish.py` → `SETS` тізіміне қосу; `python3 ulgi/_src/build.py ad01`.
2. `python3 tools/publish.py && python3 tools/ktzh_docx.py`
3. Тексеру тізімін пән мұғаліміне көрсету.

Жаңа сынып: `web/src/app/lib/config.ts`, `api/_courses.js`, `supabase` → `courses`, `telegram/index.ts` (бірдей екенін `tests/api.test.js` тексереді).

## Іске қосу (бір рет)
Кілттер репозиторийге де, чатқа да жазылмайды, тек Vercel мен Supabase баптауларына енгізіледі.
1. **Supabase**: жаңа жоба → `supabase/migrations` файлдары ретімен → `account` және `telegram` функциялары (JWT тексеруінсіз, `--no-verify-jwt`).
2. **Vercel**: жаңа жоба, айнымалылар `web/.env.example` бойынша. Көмекші керек болса, серверлік `GEMINI_API_KEY` не `ANTHROPIC_API_KEY`.
3. **Әкімші**: сайтта тіркеліп, SQL Editor-да `update profiles set is_admin = true where email = '…';`
4. **Баға**: `/admin` → «Бағалар». Қойылғанша жазылым жабық тұрады.
5. **Telegram бот** (міндетті емес): токен Supabase → Edge Functions → Secrets → `TELEGRAM_BOT_TOKEN` (қасына `SITE_URL`, `PAY_NUMBER`, `PAY_NAME`), сосын `insert into app_settings values ('functions_url', 'https://<жоба>.supabase.co/functions/v1');` және `/admin` → «Бот» → «Ботты тексеру».
