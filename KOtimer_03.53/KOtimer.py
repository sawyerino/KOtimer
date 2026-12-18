import os
import re
import threading
import time
import tkinter as tk
from tkinter import messagebox, ttk

try:
  import pygame

  PYGAME_AVAILABLE = True
except ImportError:
  PYGAME_AVAILABLE = False

import winsound

OFFSET_MOB_SEC = 5.000  # Dogus zamanindan 5 saniye once mob ismini soyler
OFFSET_HAZIR_SEC = 3.000  # Dogus zamanindan 3 saniye once Hazir der
OFFSET_VUR_SEC = 1.300  # Dogus zamanindan 1.3 saniye once Vur der

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SOUNDS_DIR = os.path.join(BASE_DIR, "sesler")

FIXED_MOB_NOTES = [
    "Pooka",
    "Lard Orc",
    "Orc Archer",
    "Troll Berserker",
    "Baron",
    "Death Knight",
    "Crimson",
    "Cardinal",
    "Tyon",
    "Troll",
    "Ash Knight",
    "Haunga",
    "Deruvish",
    "Lamia",
    "Uruk Hai   MASTER2",
    "Harpy",
    "Dragon Tooth Knight",
    "Uruk Blade",
    "Wraith",
    "Apostle",
    "Garuna",
    "Lamiros",
    "Deruvish",
    "Blood Seeker",
    "Orc Sniper",
    "Stone Golem",
    "Haunga",
    "Bugbear",
    "Raven Harpy MASTER2",
    "Sheriff",
    "Dragon tooth Knight",
    "Lamentation MASTER2",
    "Dark Stone",
    "Lich",
    "Hob Goblin  MASTER 2",
    "Troll",
    "Uruk Tron",
    "Scolar MASTER 2",
    "Manticore",
    "Burning Skeleton",
    "Lamia",
    "Fallen Angel",
    "Grell",
    "Mastadon",
    "Centaur",
    "Goblin Bouncer",
    "Harpy",
    "Tyon",
    "Stone golem",
    "Beast",
    "Gaint Golem",
    "Haunga Warrior",
    "Troll Warrior",
    "Repaer",
    "Dark Mare",
]

SCHEDULE_NORMAL_RAW = """
05.00    04.58.70 Pooka
05.06    05.04.70 Lard Orc
05.48    05.46.70 Orc Archer
06.00              Troll Berserker
06.06    06.04.70  Baron
06.48    06.46.70 Death Knight
07.00               Crimson
07.06    07.04.70  Cardinal
07.18    07.16.70 Tyon
07.30              Troll
08.18    08.16.70  Ash Knight 
08.30    08.28.70  Haunga
09.00    08.58.70 Deruvish
09.06    09.04.70 Lamia
09.36    09.34.70   Uruk Hai   MASTER2
09.48    09.46.70   Harpy
10.00    09.58.70 Dragon Tooth Knight
10.36    10.34.70 Uruk Blade
10.48    10.46.70  Wraith
11.30    11.28.70  Apostle
11.48    11.46.70  Garuna
12.18    12.16.70  Lamiros
12.30    12.28.70   Deruvish
13.00    12.58.70  Blood Seeker
13.06    13.04.70  Orc Sniper
13.18    13.16.70  Stone Golem
13.30    13.28.70  Haunga
13.36    13.34.70  Bugbear
14.18    14.16.70   Raven Harpy MASTER2
14.30    14.28.70  Sheriff
14.36    14.34.70 Dragon tooth Knight
15.48    15.46.70 Lamentation MASTER2 
16.00    TEKLEME Dark Stone
16.06    16.04.70 Lich
17.00    16.58.70 Hob Goblin  MASTER 2
17.12              Troll
17.18    17.17   Uruk Tron
18.36    18.35         Scolar  MASTER 2
18.48    18.47    Manticore
19.00    18.59    Burning Skeleton
19.06    19.05     Lamia
19.48    19.47   Fallen Angel
20.00    19.59   Grell
20.06    20.05   Mastadon
21.06    21.05   Centaur
21.18    21.17    Goblin Bouncer
21.36    21.35    Harpy
22.18    22.17  Tyon
22.30    22.29 Stone golem
22.36    22.35 Beast
23.36    23.35 Gaint Golem
23.48    23.47 Haunga Warrior
24.18    24.17 Troll Warrior
24.30    24.29 Repaer
24.38          Dark Mare
"""

SCHEDULE_06_TO_12_RAW = """
05.00    04.58.70
05.12    05.10.70
05.48    05.46.70
06.00                TEKLEME
06.12    06.10.70
06.48    06.46.70
07.00               TEKLEME
07.12    07.10.70
07.18    07.16.70
07.30 Troll
08.18    08.16.70
08.30    08.28.70
09.00    08.58.70
09.12    09.10.70
09.42    09.34.70    MASTER2
09.48    09.46.70
10.00    09.58.70
10.42    10.34.70
10.48    10.46.70
11.30 Apostle   11.28.70
11.48    11.46.70
12.18    12.16.70
12.30    12.28.70
13.00    12.58.70
13.12    13.10.70
13.18    13.16.70
13.30    13.28.70
13.42    13.34.70
14.18    14.16.70   MASTER2
14.30    14.28.70
14.42    14.34.70
15.48    15.46.70  MASTER2
16.00    TEKLEME
16.12    16.10.70
17.00    16.58.70  MASTER 2
17.12 Troll
17.18    17.17
18.42 Sheriff 18.35 MASTER 2
18.48    18.47
19.00    18.59
19.12    19.11
19.48    19.47
20.00    19.59
20.12    20.11
21.12    21.05
21.18    21.17
21.42    21.35
22.18    22.17
22.30    22.29
22.42    22.35
23.42    23.35
23.48    23.47
24.18    24.17
24.30    24.29
24.38
"""

SCHEDULE_CIFT_6_RAW = """
05.00    04.58.70
05.12    05.10.70
05.54    05.52.70
06.00       TEKLEME
06.12    06.10.70
06.54    06.52.70
07.00       TEKLEME
07.12    07.10.70
07.24    07.22.70
07.30 Troll
08.24    08.22.70
08.30    08.28.70
09.00    08.58.70
09.12    09.10.70
09.42    09.40.70
09.54    09.52.70
10.00    09.58.70
10.42    10.40.70
10.54    10.52.70
11.30 Apostle   11.28.70
11.54    11.52.70
12.24    12.22.70
12.30    12.28.70
13.00    12.58.70
13.12    13.10.70
13.24    13.22.70
13.30    13.28.70
13.42    13.40.70
14.24    14.22.70
14.30    14.28.70
14.42    14.40.70
15.54    15.52.70
16.00      TEKLEME
16.12    16.10.70
17.00    16.58.70
17.12 Troll
17.24    17.22.70
18.42 Sheriff 18.41
18.54    18.53
19.00    18.59
19.12    19.11
19.54    19.53
20.00    19.59
20.12    20.11
21.12    21.11
21.24    21.23
21.42    21.41
22.24    22.23
22.30    22.29
22.42    22.41
23.42    23.41
23.54    23.53
24.24    24.23
24.30    24.30
24.38
"""

SCHEDULE_48_6_RAW = """
05.00
05.06
05.54
06.00
06.06
06.54
07.00
07.06
07.24
07.30
08.24
08.30
09.00
09.06
09.36
09.54
10.00
10.36
10.54
11.30
11.54
12.24
12.30
13.00
13.06
13.24
13.30
13.36
14.18
14.30
14.36
15.54
16.00
16.06
17.00
17.12
17.24
18.36
18.54
19.00
19.06
19.54
20.00
20.06
21.06
21.24
21.36
22.18
22.30
22.36
23.36
23.54
24.24
24.30
24.38
"""

MODES = {
    "NORMAL": SCHEDULE_NORMAL_RAW,
    "06-12": SCHEDULE_06_TO_12_RAW,
    "CIFT 6": SCHEDULE_CIFT_6_RAW,
    "48-6": SCHEDULE_48_6_RAW,
}


def _normalize_tr(text: str) -> str:
  return (
      text.lower()
      .replace("ı", "i")
      .replace("ğ", "g")
      .replace("ü", "u")
      .replace("ş", "s")
      .replace("ö", "o")
      .replace("ç", "c")
  )


def _compact_key(text: str) -> str:
  cleaned = _normalize_tr(text)
  cleaned = cleaned.replace("cardinal", "kardinal")
  return re.sub(r"[^a-z0-9]", "", cleaned)


def _candidate_sound_dirs():
  dirs = []
  if os.path.isdir(SOUNDS_DIR):
    dirs.append(SOUNDS_DIR)
  if os.path.isdir(BASE_DIR) and BASE_DIR not in dirs:
    dirs.append(BASE_DIR)
  return dirs


def find_sound_file(key: str):
  target_compact = _compact_key(key)
  if not target_compact:
    return None

  for folder in _candidate_sound_dirs():
    for fname in os.listdir(folder):
      full_path = os.path.join(folder, fname)
      if not os.path.isfile(full_path):
        continue
      stem, ext = os.path.splitext(fname)
      if ext.lower() not in (".mp3", ".wav"):
        continue
      if _compact_key(stem) == target_compact:
        return full_path

  return None


def find_mob_sound_file(note: str):
  if not note or note == "—":
    return None

  direct = find_sound_file(note)
  if direct:
    return direct

  stripped_tekleme = re.sub(r"\btekleme\b", "", note, flags=re.IGNORECASE).strip()
  if stripped_tekleme and stripped_tekleme != note:
    found = find_sound_file(stripped_tekleme)
    if found:
      return found

  if "berseker" in _compact_key(note):
    found = find_sound_file("trollberserker")
    if found:
      return found

  return None


def parse_time_to_seconds(token: str):
  token = token.strip().replace(":", ".")
  m_full = re.fullmatch(r"(\d{1,2})\.(\d{2})\.(\d{1,2})", token)
  if m_full:
    mins = int(m_full.group(1))
    secs = int(m_full.group(2))
    centis = int(m_full.group(3).ljust(2, "0"))
    if secs < 60:
      return mins * 60 + secs + centis / 100.0
    return None

  m_short = re.fullmatch(r"(\d{1,2})\.(\d{2})", token)
  if m_short:
    mins = int(m_short.group(1))
    secs = int(m_short.group(2))
    if secs < 60:
      return mins * 60 + secs
    return None

  return None


def format_stopwatch(elapsed: float) -> str:
  if elapsed < 0:
    elapsed = 0.0
  total_centis = int(round(elapsed * 100))
  mins = total_centis // 6000
  secs = (total_centis % 6000) // 100
  centis = total_centis % 100
  return f"{mins:02d}:{secs:02d}.{centis:02d}"


def format_spawn_time(seconds: float, has_centis: bool = False) -> str:
  """Jadvaldagi doğuş vaqtını 5 dakika geri alınmış biçimde gösterir."""
  total_centis = max(0, int(round(seconds * 100)))
  mins = total_centis // 6000
  secs = (total_centis % 6000) // 100
  centis = total_centis % 100
  if has_centis:
    return f"{mins:02d}.{secs:02d}.{centis:02d}"
  return f"{mins:02d}.{secs:02d}"


def _build_row_timings(spawn_sec):
  if spawn_sec is not None:
    t_mob = max(0.0, spawn_sec - OFFSET_MOB_SEC)
    t_hazir = max(0.0, spawn_sec - OFFSET_HAZIR_SEC)
    t_vur = max(0.0, spawn_sec - OFFSET_VUR_SEC)
  else:
    t_mob = t_hazir = t_vur = None
  return t_mob, t_hazir, t_vur


def load_rows(raw_text: str, mode_key: str = "NORMAL"):
  rows = []
  row_pos = 0
  source_raw = SCHEDULE_NORMAL_RAW if mode_key == "06-12" else raw_text

  for raw_line in source_raw.splitlines():
    line = raw_line.strip()
    if not line:
      continue

    tokens = re.findall(r"\b\d{1,2}\.\d{2}(?:\.\d{1,2})?\b", line)
    if not tokens:
      continue

    raw_spawn_str = tokens[0]
    original_spawn_sec = parse_time_to_seconds(raw_spawn_str)

    # 06-12 modunda normal sürede sonu 6 ile biten (xx.06, xx.36) doğuşlara +6 sn ekle
    if (
        mode_key == "06-12"
        and original_spawn_sec is not None
        and raw_spawn_str.endswith("6")
    ):
      original_spawn_sec += 6.0

    # Tüm doğuş saatlerini 5 dakika geri al: ilk mob 00.00'da başlasın.
    spawn_sec = (
        max(0.0, original_spawn_sec - 300.0)
        if original_spawn_sec is not None
        else None
    )
    spawn_str = (
        format_spawn_time(spawn_sec, raw_spawn_str.count(".") == 2)
        if spawn_sec is not None
        else raw_spawn_str
    )

    has_second_time = len(tokens) >= 2
    second_str = tokens[1] if has_second_time else ""

    t_mob, t_hazir, t_vur = _build_row_timings(spawn_sec)

    if mode_key != "NORMAL":
      note_str = (
          FIXED_MOB_NOTES[row_pos] if row_pos < len(FIXED_MOB_NOTES) else "—"
      )
    else:
      if has_second_time:
        after_spawn = re.sub(
            rf"^\s*{re.escape(raw_spawn_str)}\s*", "", line, count=1
        )
        middle = re.sub(
            rf"\s*{re.escape(second_str)}\s*", " ", after_spawn, count=1
        ).strip()
      else:
        middle = re.sub(
            rf"^\s*{re.escape(raw_spawn_str)}\s*", "", line, count=1
        ).strip()
      note_str = re.sub(r"\s+", " ", middle) if middle else "—"

    status_str = "Bekliyor" if spawn_sec is not None else "—"

    rows.append({
        "iid": f"row_{row_pos}",
        "spawn": spawn_str,
        "spawn_sec": spawn_sec,
        "t_mob": t_mob,
        "t_hazir": t_hazir,
        "t_vur": t_vur,
        "done_mob": False,
        "done_hazir": False,
        "done_vur": False,
        "done_surealindi": False,
        "note": note_str,
        "status": status_str,
    })
    row_pos += 1
  return rows


class AudioCuePlayer:

  def __init__(self):
    self._queue = []
    self._cond = threading.Condition()
    self._mixer_ready = False
    if PYGAME_AVAILABLE:
      try:
        pygame.mixer.init()
        self._mixer_ready = True
      except Exception:
        self._mixer_ready = False

    self._thread = threading.Thread(target=self._worker, daemon=True)
    self._thread.start()

  def play_cue(self, key: str, note: str | None = None):
    item = (key, note)
    with self._cond:
      self._queue.clear()
      self._queue.append(item)
      if self._mixer_ready:
        try:
          pygame.mixer.music.stop()
        except Exception:
          pass
      self._cond.notify()

  def clear(self):
    with self._cond:
      self._queue.clear()
      if self._mixer_ready:
        try:
          pygame.mixer.music.stop()
        except Exception:
          pass

  def _resolve_path(self, key: str, note: str | None = None):
    if key == "mob" and note:
      mob_path = find_mob_sound_file(note)
      if mob_path:
        return mob_path
    return find_sound_file(key)

  def _play_blocking(self, key: str, note: str | None = None):
    path = self._resolve_path(key, note)
    if not path:
      return

    if self._mixer_ready:
      try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
          time.sleep(0.005)
        return
      except Exception:
        pass

    if path.lower().endswith(".wav"):
      try:
        winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)
      except Exception:
        pass

  def _worker(self):
    while True:
      with self._cond:
        while not self._queue:
          self._cond.wait()
        current_key, current_note = self._queue.pop(0)
      self._play_blocking(current_key, current_note)


class FTTimesApp:

  def __init__(self, root: tk.Tk):
    self.root = root
    self.root.title("FT Times - Knight Online")
    self.root.geometry("920x690")
    self.root.configure(bg="#090d16")

    self.topmost_var = tk.BooleanVar(value=False)
    self.audio = AudioCuePlayer()
    self.current_mode = "NORMAL"
    self.rows = load_rows(MODES[self.current_mode], self.current_mode)
    self.mode_buttons = {}

    self.running = False
    self.start_time = 0.0
    self.paused_elapsed = 0.0
    self.current_idx = 0

    self._setup_styles()
    self._build_ui()
    self._update_mode_button_styles()
    self._populate_table()
    self._sync_current_row_ui(select_in_tree=True)
    self._tick()

  def _setup_styles(self):
    style = ttk.Style(self.root)
    style.theme_use("clam")

    style.configure(
        "FT.Treeview",
        background="#111827",
        fieldbackground="#111827",
        foreground="#e5e7eb",
        rowheight=28,
        borderwidth=0,
        font=("Segoe UI", 10),
    )
    style.configure(
        "FT.Treeview.Heading",
        background="#1f2937",
        foreground="#f3f4f6",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
    )
    style.map(
        "FT.Treeview",
        background=[("selected", "#2563eb")],
        foreground=[("selected", "#ffffff")],
    )

  def _build_ui(self):
    tk.Label(
        self.root,
        text="FT TIMES",
        bg="#090d16",
        fg="#ffffff",
        font=("Segoe UI", 20, "bold"),
    ).pack(pady=(12, 2))

    tk.Label(
        self.root,
        text="Satir satir ilerleyen FT zamanlayici",
        bg="#090d16",
        fg="#9ca3af",
        font=("Segoe UI", 9),
    ).pack(pady=(0, 8))

    mode_frame = tk.Frame(self.root, bg="#090d16")
    mode_frame.pack(pady=(0, 10))

    for mode_key in ("NORMAL", "06-12", "CIFT 6", "48-6"):
      btn = tk.Button(
          mode_frame,
          text=mode_key,
          command=lambda m=mode_key: self.select_mode(m),
          font=("Segoe UI", 10, "bold"),
          relief="flat",
          padx=18,
          pady=6,
          cursor="hand2",
      )
      btn.pack(side="left", padx=6)
      self.mode_buttons[mode_key] = btn

    card = tk.Frame(self.root, bg="#131b26", height=86)
    card.pack(fill="x", padx=18)
    card.pack_propagate(False)

    self.spawn_big_label = tk.Label(
        card,
        text="00.00",
        bg="#131b26",
        fg="#10b981",
        font=("Consolas", 26, "bold"),
    )
    self.spawn_big_label.pack(expand=True)

    sw_frame = tk.Frame(self.root, bg="#090d16")
    sw_frame.pack(pady=(12, 10))

    tk.Label(
        sw_frame,
        text="KRONOMETRE",
        bg="#090d16",
        fg="#e5e7eb",
        font=("Segoe UI", 13, "bold"),
    ).pack(side="left", padx=(0, 14))

    self.stopwatch_label = tk.Label(
        sw_frame,
        text="00:00.00",
        bg="#090d16",
        fg="#ffffff",
        font=("Consolas", 15, "bold"),
    )
    self.stopwatch_label.pack(side="left")

    ctrl_frame = tk.Frame(self.root, bg="#090d16")
    ctrl_frame.pack(fill="x", padx=18, pady=(0, 10))

    tk.Button(
        ctrl_frame,
        text="BASLAT",
        command=self.start,
        bg="#059669",
        activebackground="#047857",
        fg="white",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=14,
        pady=8,
        cursor="hand2",
    ).pack(side="left", padx=(0, 6))

    tk.Button(
        ctrl_frame,
        text="DURAKLAT",
        command=self.pause,
        bg="#d97706",
        activebackground="#b45309",
        fg="white",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=12,
        pady=8,
        cursor="hand2",
    ).pack(side="left", padx=(0, 6))

    tk.Button(
        ctrl_frame,
        text="SIFIRLA",
        command=self.reset,
        bg="#374151",
        activebackground="#4b5563",
        fg="white",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=12,
        pady=8,
        cursor="hand2",
    ).pack(side="left", padx=(0, 6))

    tk.Button(
        ctrl_frame,
        text="-1 SN",
        command=lambda: self.adjust_time(-1.0, "-1 SN"),
        bg="#1f2937",
        activebackground="#374151",
        fg="#e5e7eb",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=10,
        pady=8,
        cursor="hand2",
    ).pack(side="left", padx=(0, 6))

    tk.Button(
        ctrl_frame,
        text="+1 SN",
        command=lambda: self.adjust_time(1.0, "+1 SN"),
        bg="#1d4ed8",
        activebackground="#1e40af",
        fg="white",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=10,
        pady=8,
        cursor="hand2",
    ).pack(side="left", padx=(0, 6))

    tk.Button(
        ctrl_frame,
        text="-0.5 SN",
        command=lambda: self.adjust_time(-0.5, "-0.5 SN"),
        bg="#1f2937",
        activebackground="#374151",
        fg="#e5e7eb",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=10,
        pady=8,
        cursor="hand2",
    ).pack(side="left", padx=(0, 6))

    tk.Button(
        ctrl_frame,
        text="+0.5 SN",
        command=lambda: self.adjust_time(0.5, "+0.5 SN"),
        bg="#1d4ed8",
        activebackground="#1e40af",
        fg="white",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=10,
        pady=8,
        cursor="hand2",
    ).pack(side="left")

    tk.Checkbutton(
        ctrl_frame,
        text="Ustte tut",
        variable=self.topmost_var,
        command=self.toggle_topmost,
        bg="#090d16",
        fg="#d1d5db",
        selectcolor="#111827",
        activebackground="#090d16",
        activeforeground="white",
        font=("Segoe UI", 10),
    ).pack(side="right")

    status_bar = tk.Frame(self.root, bg="#16202e", height=40)
    status_bar.pack(fill="x", padx=18, pady=(0, 10))
    status_bar.pack_propagate(False)

    self.status_banner = tk.Label(
        status_bar,
        text="Kronometre hazir.",
        bg="#16202e",
        fg="#10b981",
        font=("Segoe UI", 11, "bold"),
    )
    self.status_banner.pack(expand=True)

    table_frame = tk.Frame(self.root, bg="#090d16")
    table_frame.pack(fill="both", expand=True, padx=18, pady=(0, 14))

    columns = ("dogus", "not", "durum")
    self.tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        style="FT.Treeview",
        selectmode="browse",
    )

    self.tree.heading("dogus", text="DOGUS", anchor="center")
    self.tree.heading("not", text="NOT", anchor="center")
    self.tree.heading("durum", text="DURUM", anchor="center")

    self.tree.column("dogus", width=180, anchor="center")
    self.tree.column("not", width=320, anchor="center")
    self.tree.column("durum", width=180, anchor="center")

    self.tree.tag_configure("note_row", foreground="#fbbf24")
    self.tree.tag_configure("done_row", foreground="#9ca3af")
    self.tree.tag_configure("normal_row", foreground="#e5e7eb")

    scrollbar = ttk.Scrollbar(
        table_frame, orient="vertical", command=self.tree.yview
    )
    self.tree.configure(yscrollcommand=scrollbar.set)

    self.tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

  def _update_mode_button_styles(self):
    for key, btn in self.mode_buttons.items():
      if key == self.current_mode:
        btn.configure(bg="#2563eb", fg="#ffffff")
      else:
        btn.configure(bg="#131b26", fg="#cbd5e1")

  def _sync_rows_to_elapsed(self, elapsed: float):
    for row_index, r in enumerate(self.rows):
      if row_index == 0:
        r["done_surealindi"] = elapsed >= 1.0
      else:
        r["done_surealindi"] = False

      if r["spawn_sec"] is None:
        r["done_mob"] = False
        r["done_hazir"] = False
        r["done_vur"] = False
        r["status"] = "—"
        continue

      r["done_mob"] = elapsed >= r["t_mob"]
      r["done_hazir"] = elapsed >= r["t_hazir"]
      r["done_vur"] = elapsed >= r["t_vur"]

      if r["done_vur"]:
        r["status"] = "Vur"
      elif r["done_hazir"]:
        r["status"] = "Hazir"
      elif r["done_mob"]:
        r["status"] = "Mob"
      else:
        r["status"] = "Bekliyor"

    next_idx = 0
    while next_idx < len(self.rows):
      r = self.rows[next_idx]
      if r["spawn_sec"] is None or r["done_vur"]:
        next_idx += 1
      else:
        break
    self.current_idx = min(next_idx, max(0, len(self.rows) - 1))

  def select_mode(self, mode_key: str):
    if mode_key not in MODES:
      return
    self.current_mode = mode_key
    self.rows = load_rows(MODES[mode_key], self.current_mode)
    self.current_idx = 0
    elapsed = self._current_elapsed()
    self._sync_rows_to_elapsed(elapsed)
    self._update_mode_button_styles()
    self._populate_table()
    self._sync_current_row_ui(select_in_tree=True)
    self.status_banner.config(
        text=f"Mod secildi: {mode_key} ({format_stopwatch(elapsed)})",
        fg="#60a5fa",
    )

  def _set_active_row(self, iid):
    if iid and self.tree.exists(iid):
      self.tree.selection_set(iid)
      self.tree.focus(iid)
      self.tree.see(iid)

  def _sync_current_row_ui(self, select_in_tree: bool = False):
    if not self.rows:
      return
    self.current_idx = min(max(self.current_idx, 0), len(self.rows) - 1)
    cur = self.rows[self.current_idx]
    self.spawn_big_label.config(text=cur["spawn"])
    if select_in_tree:
      self._set_active_row(cur["iid"])

  def toggle_topmost(self):
    self.root.attributes("-topmost", bool(self.topmost_var.get()))

  def _current_elapsed(self) -> float:
    if self.running:
      return self.paused_elapsed + (time.perf_counter() - self.start_time)
    return self.paused_elapsed

  def start(self):
    if not self.running:
      self.start_time = time.perf_counter()
      self.running = True
      self.status_banner.config(
          text=f"Kronometre calisiyor. (Mod: {self.current_mode})", fg="#10b981"
      )

  def pause(self):
    if self.running:
      self.paused_elapsed = self._current_elapsed()
      self.running = False
      self.audio.clear()
      self.status_banner.config(
          text=f"Kronometre duraklatildi. (Mod: {self.current_mode})",
          fg="#f59e0b",
      )

  def reset(self):
    self.running = False
    self.paused_elapsed = 0.0
    self.start_time = 0.0
    self.current_idx = 0
    self.audio.clear()
    self.rows = load_rows(MODES[self.current_mode], self.current_mode)
    self.stopwatch_label.config(text="00:00.00")
    self.status_banner.config(
        text=f"Kronometre sifirlandi. (Mod: {self.current_mode})", fg="#10b981"
    )
    self._populate_table()
    self._sync_current_row_ui(select_in_tree=True)

  def adjust_time(self, delta_sec: float, label: str | None = None):
    new_elapsed = max(0.0, self._current_elapsed() + delta_sec)
    if self.running:
      self.start_time = time.perf_counter()
      self.paused_elapsed = new_elapsed
    else:
      self.paused_elapsed = new_elapsed

    self._sync_rows_to_elapsed(new_elapsed)
    self.stopwatch_label.config(text=format_stopwatch(new_elapsed))
    self._populate_table()
    self._sync_current_row_ui(select_in_tree=True)
    if label is None:
      sign = "+" if delta_sec > 0 else ""
      label = f"{sign}{delta_sec:g} SN"
    self.status_banner.config(
        text=f"{label} uygulandi ({format_stopwatch(new_elapsed)}).", fg="#60a5fa"
    )

  def _populate_table(self):
    self.tree.delete(*self.tree.get_children())
    for r in self.rows:
      if r["done_vur"]:
        tag = "done_row"
      elif r["note"] != "—":
        tag = "note_row"
      else:
        tag = "normal_row"

      self.tree.insert(
          "",
          "end",
          iid=r["iid"],
          values=(r["spawn"], r["note"], r["status"]),
          tags=(tag,),
      )

  def _tick(self):
    elapsed = self._current_elapsed()
    self.stopwatch_label.config(text=format_stopwatch(elapsed))

    if self.running and self.rows:
      while self.current_idx < len(self.rows):
        r = self.rows[self.current_idx]
        if r["spawn_sec"] is None:
          r["status"] = "—"
          self.current_idx += 1
          self._populate_table()
          self._sync_current_row_ui(select_in_tree=True)
          continue

        if self.current_idx == 0:
          if not r["done_surealindi"] and elapsed >= 1.0:
            r["done_surealindi"] = True
            r["done_mob"] = True
            r["done_hazir"] = True
            r["done_vur"] = True
            r["status"] = "Basladi"
            self.status_banner.config(text="Sure alindi", fg="#10b981")
            self.audio.play_cue("surealindi")
            self._populate_table()

            if self.current_idx + 1 < len(self.rows):
              self.current_idx += 1
              self._sync_current_row_ui(select_in_tree=True)
            else:
              self._set_active_row(r["iid"])
            continue
          break

        if not r["done_mob"] and elapsed >= r["t_mob"]:
          r["done_mob"] = True
          r["status"] = "Mob"
          self.spawn_big_label.config(text=r["spawn"])
          mob_text = r["note"] if r["note"] != "—" else r["spawn"]
          self.status_banner.config(text=f"{mob_text} (-5sn)", fg="#60a5fa")
          self.audio.play_cue("mob", r["note"])
          self._populate_table()
          self._sync_current_row_ui(select_in_tree=True)

        if not r["done_hazir"] and elapsed >= r["t_hazir"]:
          r["done_hazir"] = True
          if not r["done_vur"]:
            r["status"] = "Hazir"
          self.spawn_big_label.config(text=r["spawn"])
          self.status_banner.config(text="Hazir (-3sn)", fg="#fbbf24")
          self.audio.play_cue("hazir")
          self._populate_table()
          self._sync_current_row_ui(select_in_tree=True)

        if not r["done_vur"] and elapsed >= r["t_vur"]:
          r["done_vur"] = True
          r["status"] = "Vur"
          self.spawn_big_label.config(text=r["spawn"])
          self.status_banner.config(text="Vur (-1.3sn)", fg="#34d399")
          self.audio.play_cue("vur")
          self._populate_table()

          if self.current_idx + 1 < len(self.rows):
            self.current_idx += 1
            self._sync_current_row_ui(select_in_tree=True)
          else:
            self._set_active_row(r["iid"])
          continue

        break

    self.root.after(5, self._tick)


def main():
  root = tk.Tk()
  FTTimesApp(root)
  root.mainloop()


if __name__ == "__main__":
  try:
    main()
  except Exception as exc:
    try:
      err_root = tk.Tk()
      err_root.withdraw()
      messagebox.showerror("Program Hatasi", f"{type(exc).__name__}: {exc}")
      err_root.destroy()
    except Exception:
      pass
