import { Composition } from "remotion";
import { IcaireOutreachMotion } from "./IcaireOutreachMotion";

const FPS = 30;
const DURATION_IN_FRAMES = 240;

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="IcaireOutreachPracticalSkills"
        component={IcaireOutreachMotion}
        durationInFrames={DURATION_IN_FRAMES}
        fps={FPS}
        width={1080}
        height={1350}
        defaultProps={{ clipId: "practicalSkills" }}
      />
      <Composition
        id="IcaireOutreachRealWork"
        component={IcaireOutreachMotion}
        durationInFrames={DURATION_IN_FRAMES}
        fps={FPS}
        width={1080}
        height={1350}
        defaultProps={{ clipId: "realWork" }}
      />
      <Composition
        id="IcaireOutreachFramework"
        component={IcaireOutreachMotion}
        durationInFrames={DURATION_IN_FRAMES}
        fps={FPS}
        width={1080}
        height={1350}
        defaultProps={{ clipId: "framework" }}
      />
      <Composition
        id="IcaireOutreachRegister"
        component={IcaireOutreachMotion}
        durationInFrames={DURATION_IN_FRAMES}
        fps={FPS}
        width={1080}
        height={1350}
        defaultProps={{ clipId: "register" }}
      />
    </>
  );
};
