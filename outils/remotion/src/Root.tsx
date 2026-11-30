import React from "react";
import {Composition, staticFile} from "remotion";
import {Overlay} from "./Overlay";
import data from "../public/data.json";

export const Root: React.FC = () => (
  <Composition id="Overlay" component={Overlay} durationInFrames={49 * 30} fps={30} width={1080} height={1920} defaultProps={{data}} />
);
