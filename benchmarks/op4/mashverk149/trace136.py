from pathlib import Path
exec(Path(__file__).with_name('duck136.py').read_text())
np.savetxt(y/'follower136.csv',np.column_stack((np.arange(len(q))*2/3,q[:,0],q[:,1]/32767,q[:,2:])),delimiter=',',fmt='%.9g',header='ms,amp_vol,detector_source,msq_kick,msq_wet,msq_control',comments='')
