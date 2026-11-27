"""Executable examples for the Markdown docs, using the actual v0.6.8 engine.

Run from repository root: python docs/examples_rule_scenarios.py
This never edits games/, studio_projects/ or working project files.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from butterfly.engine import calculate_layer
from butterfly.batch import commit_batch, BatchRejected
from butterfly.combat import move, resolve


def tilespec(name, group, bonuses):
    levels = '\n'.join('#Level_' + str(i) + '\n' + ''.join(bonuses.get(i, [])) for i in range(1, 7))
    return f'===>\nName: {name};\nColor: {group};\nBonuses:\n{levels}\n;\n<===\n'


def layout(items):
    return '===>\n' + ''.join('{ %d, %d, %d,}\n' % item for item in items) + '<======>\n'


def road_cycle():
    with TemporaryDirectory() as dirname:
        base = Path(dirname)
        effect = {1: ['+Tile.AllNeighbours.RankUp,\n'], 2: ['+Tile.AllNeighbours.RankDown,\n']}
        (base / 'tiles.dat').write_text(tilespec('Road', 'road', effect) + tilespec('Field', 'field', effect))
        target = base / 'layout.dat'
        target.write_text(layout([(1, 0, 2)]))
        before = target.read_bytes()
        assert calculate_layer(base / 'tiles.dat', target)['status'] == 'STABLE'
        try:
            commit_batch(None, base / 'tiles.dat', target, {(0, 0): 1})
        except BatchRejected as exc:
            assert 'CYCLE_DETECTED' in str(exc), exc
        else:
            raise AssertionError('unstable Road placement was not rejected')
        assert target.read_bytes() == before
        print('Road: cycle detected; placement rejected; live map unchanged')


def farming():
    with TemporaryDirectory() as dirname:
        base = Path(dirname)
        defs = (tilespec('Wheat','wheat', {1:['+Tile.NeighboursInGroup(corn).RankUp,\n']})
                + tilespec('Corn','corn', {2:['+Tile.NeighboursInGroup(wheat).RankUp,\n']}))
        (base / 'tiles.dat').write_text(defs)
        scenarios = [([(0,0,1)], [1]),
                     ([(0,0,1),(1,0,2)], [2,2]),
                     ([(0,0,1),(1,0,2),(2,0,1)], [2,3,2])]
        for cells, ranks in scenarios:
            (base / 'layout.dat').write_text(layout(cells))
            result = calculate_layer(base / 'tiles.dat', base / 'layout.dat')
            assert result['status'] == 'STABLE', result
            assert [t['rank'] for t in result['tiles']] == ranks, result
            print('Farming:', [t['rank'] for t in result['tiles']])


def positional_combat():
    def unit(uid,kind,x,y,side):
        return dict(id=uid,type=kind,x=x,y=y,owner=side)
    def aura(target, delta):
        return dict(mode='AREA',target=target,range=1,delta=delta,strategy=None)
    def spec(movement, rank1):
        return dict(movement=movement, rank_auras=True, effects=[],
                    levels={i: rank1 if i == 1 else [] for i in range(1,7)})
    defs = {'guard': spec(1, []),
            'medic': spec(3, [aura('FRIENDLY',1)]),
            'raider': spec(1, [aura('ENEMY',-1)])}
    units = [unit('guard','guard',1,0,'player'),
             unit('medic','medic',0,0,'player'),
             unit('raider','raider',2,0,'enemy')]
    before, casualties, log = resolve(units, defs)
    assert not casualties and {u['id']:u['rank'] for u in before}['guard'] == 1
    after, casualties, log = move(units,'medic',0,2,defs,{(x,y) for x in range(4) for y in range(4)})
    assert casualties == ['guard']
    assert {u['id'] for u in after} == {'medic','raider'}
    print('Battlefield: move Medic (0,0) -> (0,2); Guard removed:', casualties)


if __name__ == '__main__':
    road_cycle()
    farming()
    positional_combat()
    print('All three documented scenarios verified.')
