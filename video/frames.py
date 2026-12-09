import json, subprocess, time, urllib.request, base64, sys, websocket
# 사용: frames.py URL OUTDIR FPS DURATION [times(csv) for preview]
url, outdir, fps, dur = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
times = [float(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else [i / fps for i in range(int(dur * fps))]
port = '9444'
p = subprocess.Popen(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                      '--remote-debugging-port=' + port, '--user-data-dir=/tmp/chprof-vid', 'about:blank'],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for _ in range(50):
    try:
        tabs = json.load(urllib.request.urlopen('http://127.0.0.1:%s/json' % port)); break
    except Exception:
        time.sleep(.2)
ws = websocket.create_connection([t for t in tabs if t['type'] == 'page'][0]['webSocketDebuggerUrl'], suppress_origin=True)
n = [0]
def cmd(m, **pa):
    n[0] += 1; ws.send(json.dumps({'id': n[0], 'method': m, 'params': pa}))
    while True:
        r = json.loads(ws.recv())
        if r.get('id') == n[0]:
            if 'error' in r: raise RuntimeError(r)
            return r.get('result')
cmd('Emulation.setDeviceMetricsOverride', width=1280, height=720, deviceScaleFactor=1, mobile=False)
cmd('Page.navigate', url=url); time.sleep(2)
for i, t in enumerate(times):
    cmd('Runtime.evaluate', expression=f'render({t})')
    d = cmd('Page.captureScreenshot', format='png')['data']
    open(f'{outdir}/f{i:05d}.png', 'wb').write(base64.b64decode(d))
p.kill()
print('frames', len(times))
