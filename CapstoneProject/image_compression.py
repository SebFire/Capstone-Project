import cv2  
import numpy as np  

class HandBorderModel:
    def __init__(self,
                 onnx_path="hand_detector.onnx", 
                 input_size=320,                
                 conf_thresh=0.5,                
                 nms_thresh=0.4,                
                 padding=10,                    
                 smooth_alpha=0.7):             

        self.net = cv2.dnn.readNetFromONNX(onnx_path)  
        self.input_size = input_size 
        self.conf_thresh = conf_thresh 
        self.nms_thresh = nms_thresh 
        self.padding = padding 
        self.alpha = smooth_alpha  
        self.prev_bbox = None 
                   
    def _smooth_bbox(self, prev, curr):
      
        if prev is None:
            return curr
     
        return tuple(int(self.alpha * p + (1 - self.alpha) * c) for p, c in zip(prev, curr))

    def _preprocess(self, frame):
       
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        resized = cv2.resize(rgb, (self.input_size, self.input_size))
       
        norm = resized.astype(np.float32) / 255.0
       
        chw = np.transpose(norm, (2, 0, 1))
       
        blob = np.expand_dims(chw, axis=0)
       
        return blob

    def _postprocess(self, output, orig_w, orig_h):
        """
        IMPORTANT:
        This function assumes your model outputs detections shaped like:
            [N, 6] where each row is:
            [x1, y1, x2, y2, confidence, class_id]
        And x/y are normalized 0..1 relative to the original image.
        If your model format differs, only change this function.
        """

        det = output  
        if det is None or len(det) == 0: 
            return None  

        boxes = []  
        scores = [] 

        for row in det: 
            x1, y1, x2, y2, conf, _cls = row  
            if conf < self.conf_thresh:  
                continue 

            
            x1 = int(x1 * orig_w)
            y1 = int(y1 * orig_h)
            x2 = int(x2 * orig_w)
            y2 = int(y2 * orig_h)

            
            boxes.append([x1, y1, x2 - x1, y2 - y1])
            scores.append(float(conf))

        if not boxes: 
            return None 

        idxs = cv2.dnn.NMSBoxes(boxes, scores, self.conf_thresh, self.nms_thresh)
        if len(idxs) == 0:  
            return None  

        best = idxs.flatten()[0]  
        x, y, w, h = boxes[best] 
        return (x, y, x + w, y + h) 

    def detect_and_draw(self, frame):
        """
        Input:  frame (normal camera frame)
        Output: frame_with_box (same frame, with a border around the hand)
        """

        orig_h, orig_w = frame.shape[:2]  
      
        blob = self._preprocess(frame) 
        self.net.setInput(blob) 
        output = self.net.forward() 


        if len(output.shape) == 3:  
            output = output[0]  

        bbox = self._postprocess(output, orig_w, orig_h)  

        if bbox is None:  
            self.prev_bbox = None 
            return frame 
        x1, y1, x2, y2 = bbox  

        x1 = max(0, x1 - self.padding)
        y1 = max(0, y1 - self.padding)
        x2 = min(orig_w - 1, x2 + self.padding)
        y2 = min(orig_h - 1, y2 + self.padding)

        bbox = (x1, y1, x2, y2) 
        bbox = self._smooth_bbox(self.prev_bbox, bbox)  
        self.prev_bbox = bbox  
        x1, y1, x2, y2 = bbox  

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        return frame 
