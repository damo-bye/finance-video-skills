# Original storyboard using the upstream vs6 component. Replace demo values and timings for a real project.
segment = G('S01')
scene = Scene('operating-contrast', segment.t0, {'type': 'dark', 'v': 1}, sway=0)
scene.cam(segment.t0, x=960, y=540, s=1.0)
scene.add(
    'vs6', segment.t0, x=960, y=500, w=1660, h=720, vs='对比', nodof=True,
    a=dict(l='门店数', v='120', u='家', t=0.35, s='本期', pts=[dict(s='上期 100 家', t=1.0)]),
    b=dict(l='营业收入', v='0.9', u='亿元', t=1.75, s='本期', pts=[dict(s='上期 1.0 亿元', t=2.45)]),
)
show(scene, segment.t0, segment.t1)
KF.extend([('opening', 0.75), ('hold', 5.0)])
