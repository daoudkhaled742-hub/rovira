import pycolmap,sys,os,shutil,json,numpy as np,time
n,a,b,st=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);t0=time.time()
d=f'c/{n}';shutil.rmtree(d,ignore_errors=True);os.makedirs(d+'/i')
for i in range(a,b+1,st):os.symlink(os.path.abspath(f'f/{i:05d}.jpg'),f'{d}/i/{i:05d}.jpg')
db=d+'/db';eo=pycolmap.FeatureExtractionOptions();eo.num_threads=2;eo.use_gpu=False
eo.sift.max_num_features=3000;eo.sift.peak_threshold=.0025
ro=pycolmap.ImageReaderOptions();ro.camera_model='SIMPLE_RADIAL';ro.camera_params=sys.argv[5] if len(sys.argv)>5 else '520,360,640,0'
pycolmap.extract_features(db,d+'/i',camera_mode=pycolmap.CameraMode.SINGLE,reader_options=ro,extraction_options=eo)
mo=pycolmap.FeatureMatchingOptions();mo.num_threads=2;mo.use_gpu=False
po=pycolmap.SequentialPairingOptions();po.overlap=14;po.quadratic_overlap=True
pycolmap.match_sequential(db,matching_options=mo,pairing_options=po)
o=pycolmap.IncrementalPipelineOptions();o.num_threads=2;o.multiple_models=False;o.mapper.init_min_tri_angle=4;o.mapper.init_max_forward_motion=.99;o.min_num_matches=12;o.mapper.abs_pose_min_num_inliers=12;o.mapper.init_min_num_inliers=40;o.ba_global_max_num_iterations=25
FX=len(sys.argv)>5
if FX:
    o.ba_refine_focal_length=False;o.ba_refine_extra_params=False
R=pycolmap.incremental_mapping(db,d+'/i',d,options=o)
for k,r in R.items():
    c=list(r.cameras.values())[0];print(n,'reg',r.num_reg_images(),'of',len(range(a,b+1,st)),'pts',r.num_points3D(),'err',round(r.compute_mean_reprojection_error(),2),'cam',np.round(c.params,3),round(time.time()-t0),'s')
if not R:print(n,'FAIL',round(time.time()-t0))
