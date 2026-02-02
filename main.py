from videoUtility import read_video, write_video

def main():
    # read vid
    frames = read_video('input_video/Man Up Possession by Christopher Newport.MP4')

    # save vid
    write_video(frames, 'output_videos/processed_video.avi')

if __name__=="__main__":
    main()