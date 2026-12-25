#!/usr/bin/env python3
"""Headless simulation at 390x844: boot, human-pace play, pilot/planet closeups,
hazard stage, win+save, next stage, death->fail->retry, pause. Zero-error gate.
Usage: sim.py <prefix>"""
import sys, os, json, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREFIX = sys.argv[1] if len(sys.argv) > 1 else "sim"
SHOT = os.path.join(ROOT, "screenshots")
os.makedirs(SHOT, exist_ok=True)
Q = type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda s, *a: None})
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=ROOT))
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{port}/index.html"
report = {"prefix": PREFIX, "errors": [], "http": [], "steps": {}}

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/home/hatch/.cache/ms-playwright/chromium-1260/chrome-linux64/chrome",
                          args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--no-sandbox"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1,
                        is_mobile=True, has_touch=True,
                        user_agent="Mozilla/5.0 (Linux; Android 14; SM-A165F) AppleWebKit/537.36 Chrome/126 Mobile Safari/537.36")
    page = ctx.new_page()
    page.on("pageerror", lambda e: report["errors"].append(str(e)))
    page.on("response", lambda r: report["http"].append(f"{r.status} {r.url}") if r.status >= 400 else None)
    ext = []
    page.on("request", lambda r: ext.append(r.url) if not r.url.startswith(f"http://127.0.0.1:{port}")
            and not r.url.startswith(("data:", "blob:")) else None)

    page.goto(URL)
    page.wait_for_timeout(3000)
    report["steps"]["title"] = page.evaluate("document.getElementById('title').classList.contains('on')")
    report["steps"]["fps_title"] = page.evaluate("window.__fps||0")
    page.screenshot(path=os.path.join(SHOT, f"{PREFIX}-title.png"))

    page.click("#bPlay"); page.wait_for_timeout(500)
    if page.evaluate("document.getElementById('tut').classList.contains('on')"):
        page.click("#tutOk")
    try:
        page.wait_for_function("__game.state==='play'", timeout=60000)
    except Exception as e:
        report["errors"].append("never reached play: " + str(e)[:120])
    report["steps"]["hud"] = page.evaluate("document.getElementById('hud').classList.contains('on')")
    report["steps"]["state"] = page.evaluate("__game.state")
    page.screenshot(path=os.path.join(SHOT, f"{PREFIX}-game-orbit.png"))

    # human-pace hold/release cycles
    for i in range(5):
        page.mouse.move(195, 500); page.mouse.down(); page.wait_for_timeout(600); page.mouse.up()
        page.wait_for_timeout(1300)
        if i == 1:
            page.screenshot(path=os.path.join(SHOT, f"{PREFIX}-game-play.png"))
    report["steps"]["after_play"] = page.evaluate(
        "({state:__game.state,mode:__game.shipState.mode,lives:__game.lives,shards:__game.gotShards,time:+__game.time.toFixed(1)})")

    # pilot closeup: freeze, place ship heading up beside planet, camera close
    page.evaluate("""() => { const g=__game; g.paused=true;
      g.ship.position.set(13,2,0.5); g.ship.rotation.z=0;
      g.camera.position.set(13,2,34); g.camera.lookAt(13,2,0); }""")
    page.wait_for_timeout(700)
    page.screenshot(path=os.path.join(SHOT, f"{PREFIX}-pilot-closeup.png"))
    # advance run phase manually for a second pose
    page.evaluate("""() => { const g=__game;
      for(let i=0;i<26;i++) g.ship.userData.pilot.ph += 0.09;
      g.camera.position.set(13,2,34); g.camera.lookAt(13,2,0); }""")
    # limb pose only changes via _animPilot in loop; unpause briefly with ship parked in orbit
    page.evaluate("""() => { const g=__game; g.paused=false;
      g.shipState={mode:'orbit',pi:0,r:13,a:0,dir:1,x:13,y:0,vx:0,vy:20,lastPi:-1,alive:true,inv:9};
      g.state='play'; g.camX=6.5; g.camY=8.5; }""")
    page.wait_for_timeout(900)
    page.screenshot(path=os.path.join(SHOT, f"{PREFIX}-game-orbit2.png"))

    # hazard stage visual (rocks + laser drone + gate sector 2)
    page.evaluate("() => { __game.loadStage(4); __game.demo=false; __game.startPlay(); }")
    page.wait_for_timeout(1800)
    page.screenshot(path=os.path.join(SHOT, f"{PREFIX}-hazards.png"))
    report["steps"]["hazard_stage"] = page.evaluate(
        "({stage:__game.stageIndex,lasers:__game.lasers.length,planets:__game.planets.length})")

    # win path: fly into gate
    page.evaluate("""() => { const g=__game; g.state='play';
      g.shipState.mode='fly'; g.shipState.x=g.gate.position.x; g.shipState.y=g.gate.position.y-2;
      g.shipState.vx=0; g.shipState.vy=14; g.shipState.inv=9; }""")
    page.wait_for_timeout(3500)
    report["steps"]["win_screen"] = page.evaluate("document.getElementById('win').classList.contains('on')")
    report["steps"]["save_after_win"] = page.evaluate("localStorage.getItem('orbit_save_v1')")
    page.screenshot(path=os.path.join(SHOT, f"{PREFIX}-win.png"))

    # next stage, then death -> fail -> retry
    if report["steps"]["win_screen"]:
        page.click("#wNext"); page.wait_for_timeout(1500)
        report["steps"]["next_stage"] = page.evaluate("__game.stageIndex")
    page.evaluate("""() => { const g=__game; g.state='play'; g.lives=1; g.shipState.inv=0; g.crash('test'); }""")
    try:
        page.wait_for_function("document.getElementById('fail').classList.contains('on')", timeout=40000)
    except Exception as e:
        report["errors"].append("fail screen never showed: " + str(e)[:120])
    report["steps"]["fail_screen"] = page.evaluate("document.getElementById('fail').classList.contains('on')")
    page.screenshot(path=os.path.join(SHOT, f"{PREFIX}-fail.png"))
    if report["steps"]["fail_screen"]:
        page.click("#fRetry")
        try:
            page.wait_for_function("__game.state==='play' && __game.lives===3", timeout=60000)
        except Exception as e:
            report["errors"].append("retry never reached play: " + str(e)[:120])
        report["steps"]["after_retry"] = page.evaluate("({state:__game.state,lives:__game.lives})")

    # pause/resume + map
    if page.evaluate("document.getElementById('hud').classList.contains('on')"):
        page.click("#pauseBtn"); page.wait_for_timeout(400)
        report["steps"]["pause"] = page.evaluate("document.getElementById('pause').classList.contains('on')")
        page.click("#pMap"); page.wait_for_timeout(600)
        report["steps"]["map"] = page.evaluate("document.getElementById('map').classList.contains('on')")
        page.screenshot(path=os.path.join(SHOT, f"{PREFIX}-map.png"))

    report["steps"]["fps_end"] = page.evaluate("window.__fps||0")
    report["external_requests"] = ext
    b.close()
srv.shutdown()
print(json.dumps(report, ensure_ascii=False, indent=1))
